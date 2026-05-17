#!/usr/bin/env python3
"""
Wiki知识库完整Lint检查脚本
检查范围：sources, topics, entities, syntheses, glossaries, indexes
"""

import os
import re
import yaml
from datetime import datetime
from collections import defaultdict
import json

# 配置
WIKI_DIR = "/sessions/6a01db8f27777dd587dfce34/workspace/wiki"
OUTPUT_FILE = "/sessions/6a01db8f27777dd587dfce34/workspace/ops/lint/lint-final-2026-05-12.md"

# 有效status值
VALID_STATUSES = {"draft", "review", "complete", "archived"}

# 必需frontmatter字段
REQUIRED_FIELDS = ["title", "type", "status", "created", "updated"]
OPTIONAL_FIELDS = ["source_refs", "tags"]

# 日期格式正则
DATE_PATTERN = re.compile(r'^\d{4}-\d{2}-\d{2}$')

# Wikilink正则 [[target|alias]] 或 [[target]]
WIKILINK_PATTERN = re.compile(r'\[\[([^\]|]+)(?:\|[^\]]+)?\]\]')

# Source Basis部分正则
SOURCE_BASIS_PATTERN = re.compile(r'^##?\s*Source\s*Basis', re.IGNORECASE | re.MULTILINE)

# 问题存储
issues = {
    "broken_wikilinks": [],
    "missing_frontmatter": [],
    "missing_required_field": defaultdict(list),
    "invalid_status": [],
    "invalid_date_format": [],
    "missing_source_basis": [],
    "yaml_parse_error": [],
    "empty_file": []
}

# 统计
stats = {
    "total_files": 0,
    "by_type": defaultdict(int),
    "by_status": defaultdict(int),
    "issues_count": defaultdict(int)
}

# 所有存在的文件（用于断链检查）
existing_files = set()
file_path_map = {}  # 文件名到路径的映射

def scan_all_files():
    """扫描所有markdown文件"""
    all_files = []
    for root, dirs, files in os.walk(WIKI_DIR):
        for file in files:
            if file.endswith('.md'):
                filepath = os.path.join(root, file)
                all_files.append(filepath)
                existing_files.add(filepath)
                # 映射文件名（不含扩展名）到路径
                file_key = file.replace('.md', '')
                file_path_map[file_key] = filepath
                file_path_map[file.lower().replace('.md', '')] = filepath
    return all_files

def parse_frontmatter(content):
    """解析YAML frontmatter"""
    if not content.startswith('---'):
        return None, content

    try:
        parts = content.split('---', 2)
        if len(parts) < 3:
            return None, content
        frontmatter = yaml.safe_load(parts[1])
        body = parts[2]
        return frontmatter, body
    except Exception as e:
        return None, content, str(e)
    return None, content

def check_date_format(date_str):
    """检查日期格式是否为YYYY-MM-DD"""
    if not date_str:
        return False
    if not DATE_PATTERN.match(str(date_str)):
        return False
    try:
        datetime.strptime(str(date_str), '%Y-%m-%d')
        return True
    except:
        return False

def resolve_wikilink(target):
    """解析wikilink目标到实际文件路径"""
    # 直接匹配文件名
    if target in file_path_map:
        return file_path_map[target]

    # 尝试小写匹配
    if target.lower() in file_path_map:
        return file_path_map[target.lower()]

    # 尝试在各级目录中查找
    for base in ['sources', 'topics', 'entities', 'syntheses', 'glossaries', 'indexes']:
        path = os.path.join(WIKI_DIR, base, f"{target}.md")
        if path in existing_files:
            return path
        path_lower = os.path.join(WIKI_DIR, base, f"{target.lower()}.md")
        if path_lower in existing_files:
            return path_lower

    return None

def check_file(filepath):
    """检查单个文件"""
    stats["total_files"] += 1

    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception as e:
        issues["yaml_parse_error"].append({
            "file": filepath,
            "error": f"无法读取文件: {str(e)}"
        })
        return

    if not content.strip():
        issues["empty_file"].append({"file": filepath})
        return

    # 解析frontmatter
    result = parse_frontmatter(content)
    if len(result) == 3:
        frontmatter, body, error = result
        issues["yaml_parse_error"].append({
            "file": filepath,
            "error": f"YAML解析错误: {error}"
        })
        return
    else:
        frontmatter, body = result

    if frontmatter is None:
        issues["missing_frontmatter"].append({"file": filepath})
        return

    # 检查必需字段
    for field in REQUIRED_FIELDS:
        if field not in frontmatter or frontmatter[field] is None:
            issues["missing_required_field"][field].append(filepath)

    # 检查type字段并统计
    doc_type = frontmatter.get('type', 'unknown')
    stats["by_type"][doc_type] += 1

    # 检查status字段
    status = frontmatter.get('status', '')
    if status:
        stats["by_status"][status] += 1
        if status not in VALID_STATUSES:
            issues["invalid_status"].append({
                "file": filepath,
                "status": status
            })

    # 检查日期格式
    for date_field in ['created', 'updated']:
        if date_field in frontmatter and frontmatter[date_field]:
            if not check_date_format(frontmatter[date_field]):
                issues["invalid_date_format"].append({
                    "file": filepath,
                    "field": date_field,
                    "value": frontmatter[date_field]
                })

    # 检查Source Basis部分（仅topic/entity/synthesis类型）
    if doc_type in ['topic', 'entity', 'synthesis']:
        if not SOURCE_BASIS_PATTERN.search(body):
            issues["missing_source_basis"].append({
                "file": filepath,
                "type": doc_type
            })

    # 检查wikilinks
    wikilinks = WIKILINK_PATTERN.findall(content)
    for link in wikilinks:
        target = link.strip()
        if not resolve_wikilink(target):
            issues["broken_wikilinks"].append({
                "file": filepath,
                "target": target
            })

def generate_report():
    """生成报告"""
    report = []
    report.append("# Wiki知识库Lint检查报告")
    report.append(f"\n生成时间: 2026-05-12")
    report.append(f"检查目录: {WIKI_DIR}")
    report.append("")

    # 统计概览
    report.append("## 统计概览")
    report.append(f"\n- 总文件数: {stats['total_files']}")
    report.append("")

    # 按类型统计
    report.append("### 按类型统计")
    for doc_type, count in sorted(stats["by_type"].items()):
        report.append(f"- {doc_type}: {count}")
    report.append("")

    # 按status统计
    report.append("### 按Status统计")
    for status, count in sorted(stats["by_status"].items()):
        report.append(f"- {status}: {count}")
    report.append("")

    # 问题汇总
    report.append("## 问题汇总")
    total_issues = (
        len(issues["broken_wikilinks"]) +
        len(issues["missing_frontmatter"]) +
        sum(len(v) for v in issues["missing_required_field"].values()) +
        len(issues["invalid_status"]) +
        len(issues["invalid_date_format"]) +
        len(issues["missing_source_basis"]) +
        len(issues["yaml_parse_error"]) +
        len(issues["empty_file"])
    )
    report.append(f"\n总问题数: {total_issues}")
    report.append("")

    # 各类问题统计
    report.append("### 按问题类型统计")
    report.append(f"- 断链 (Broken Wikilinks): {len(issues['broken_wikilinks'])}")
    report.append(f"- 缺少Frontmatter: {len(issues['missing_frontmatter'])}")
    report.append(f"- YAML解析错误: {len(issues['yaml_parse_error'])}")
    report.append(f"- 空文件: {len(issues['empty_file'])}")

    for field in REQUIRED_FIELDS:
        count = len(issues["missing_required_field"].get(field, []))
        if count > 0:
            report.append(f"- 缺少必需字段 '{field}': {count}")

    report.append(f"- 无效Status值: {len(issues['invalid_status'])}")
    report.append(f"- 无效日期格式: {len(issues['invalid_date_format'])}")
    report.append(f"- 缺少Source Basis部分: {len(issues['missing_source_basis'])}")
    report.append("")

    # 详细问题列表
    report.append("## 详细问题列表")
    report.append("")

    # 1. 断链
    if issues["broken_wikilinks"]:
        report.append("### 1. 断链 (Broken Wikilinks)")
        report.append("")
        # 按目标分组
        by_target = defaultdict(list)
        for item in issues["broken_wikilinks"]:
            by_target[item["target"]].append(item["file"])

        for target, files in sorted(by_target.items(), key=lambda x: -len(x[1])):
            report.append(f"**目标: [[{target}]]** - 被引用 {len(files)} 次")
            for f in files[:5]:  # 只显示前5个
                report.append(f"  - {f}")
            if len(files) > 5:
                report.append(f"  ... 还有 {len(files) - 5} 个文件")
            report.append("")

    # 2. 缺少Frontmatter
    if issues["missing_frontmatter"]:
        report.append("### 2. 缺少Frontmatter")
        report.append("")
        for item in issues["missing_frontmatter"]:
            report.append(f"- {item['file']}")
        report.append("")

    # 3. YAML解析错误
    if issues["yaml_parse_error"]:
        report.append("### 3. YAML解析错误")
        report.append("")
        for item in issues["yaml_parse_error"]:
            report.append(f"- {item['file']}")
            report.append(f"  错误: {item['error']}")
        report.append("")

    # 4. 空文件
    if issues["empty_file"]:
        report.append("### 4. 空文件")
        report.append("")
        for item in issues["empty_file"]:
            report.append(f"- {item['file']}")
        report.append("")

    # 5. 缺少必需字段
    for field in REQUIRED_FIELDS:
        if issues["missing_required_field"].get(field):
            report.append(f"### 5. 缺少必需字段 '{field}'")
            report.append("")
            for filepath in issues["missing_required_field"][field]:
                report.append(f"- {filepath}")
            report.append("")

    # 6. 无效Status值
    if issues["invalid_status"]:
        report.append("### 6. 无效Status值")
        report.append("")
        report.append("有效值应为: draft, review, complete, archived")
        report.append("")
        for item in issues["invalid_status"]:
            report.append(f"- {item['file']}: '{item['status']}'")
        report.append("")

    # 7. 无效日期格式
    if issues["invalid_date_format"]:
        report.append("### 7. 无效日期格式")
        report.append("")
        report.append("日期格式应为: YYYY-MM-DD")
        report.append("")
        for item in issues["invalid_date_format"]:
            report.append(f"- {item['file']}: {item['field']} = '{item['value']}'")
        report.append("")

    # 8. 缺少Source Basis部分
    if issues["missing_source_basis"]:
        report.append("### 8. 缺少Source Basis部分 (topic/entity/synthesis类型)")
        report.append("")
        for item in issues["missing_source_basis"]:
            report.append(f"- {item['file']} (type: {item['type']})")
        report.append("")

    # 写入文件
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        f.write('\n'.join(report))

    print(f"报告已保存到: {OUTPUT_FILE}")
    print(f"总文件数: {stats['total_files']}")
    print(f"总问题数: {total_issues}")

    return total_issues

def main():
    print("开始扫描所有文件...")
    all_files = scan_all_files()
    print(f"找到 {len(all_files)} 个文件")

    print("开始检查文件...")
    for i, filepath in enumerate(all_files, 1):
        if i % 500 == 0:
            print(f"  已检查 {i}/{len(all_files)} 个文件...")
        check_file(filepath)

    print("生成报告...")
    total = generate_report()

    # 同时生成JSON格式的详细数据
    json_output = {
        "stats": dict(stats),
        "issues": issues,
        "summary": {
            "total_files": stats["total_files"],
            "total_issues": total
        }
    }

    json_file = OUTPUT_FILE.replace('.md', '.json')
    with open(json_file, 'w', encoding='utf-8') as f:
        json.dump(json_output, f, ensure_ascii=False, indent=2)
    print(f"JSON数据已保存到: {json_file}")

if __name__ == "__main__":
    main()
