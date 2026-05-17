#!/usr/bin/env python3
"""
Wiki知识库完整Lint检查脚本
按照AGENTS.md规范验证所有页面
"""

import os
import re
import json
import yaml
from pathlib import Path
from datetime import datetime
from collections import defaultdict

# 配置
WIKI_DIR = Path("/sessions/6a01db8f27777dd587dfce34/workspace/wiki")
OUTPUT_DIR = Path("/sessions/6a01db8f27777dd587dfce34/workspace/ops/lint")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# 有效状态值
VALID_STATUSES = {"draft", "review", "complete", "archived"}

# 日期格式正则
DATE_PATTERN = re.compile(r'^\d{4}-\d{2}-\d{2}$')

# Wikilink正则 - 匹配 [[link]] 或 [[path/link|text]]
WIKILINK_PATTERN = re.compile(r'\[\[([^\]|]+)(?:\|[^\]]+)?\]\]')

# Frontmatter正则
FRONTMATTER_PATTERN = re.compile(r'^---\s*\n(.*?)\n---\s*\n', re.DOTALL)

# 必需字段
REQUIRED_FIELDS = {"title", "type", "status", "created", "updated", "source_refs", "tags"}

# 模板标准章节
TEMPLATE_SECTIONS = {
    "topic": ["Overview", "Current Understanding", "Key Questions", "Competing Views", "Related Entities", "Related Pages", "Source Basis"],
    "entity": ["Identity", "Summary", "Key Facts", "Relationships", "Open Questions", "Source Basis"],
    "synthesis": ["Scope", "Synthesis", "Evidence", "Tensions And Gaps", "Next Investigation", "Source Basis"]
}

class LintChecker:
    def __init__(self):
        self.all_files = []
        self.all_pages = {}  # 文件名 -> 文件路径映射
        self.issues = []
        self.stats = {
            "total_files": 0,
            "by_type": defaultdict(int),
            "by_status": defaultdict(int),
            "frontmatter_issues": 0,
            "broken_links": 0,
            "missing_source_basis": 0,
            "template_issues": 0,
            "date_format_issues": 0,
            "status_issues": 0
        }

    def scan_files(self):
        """扫描所有wiki文件"""
        for subdir in ["sources", "topics", "entities", "syntheses", "glossaries", "indexes", "templates"]:
            path = WIKI_DIR / subdir
            if path.exists():
                for md_file in path.glob("*.md"):
                    self.all_files.append(md_file)
                    # 记录页面名（不含扩展名）
                    page_name = md_file.stem
                    self.all_pages[page_name] = md_file

        self.stats["total_files"] = len(self.all_files)
        print(f"扫描到 {len(self.all_files)} 个文件")

    def parse_frontmatter(self, content, file_path):
        """解析frontmatter"""
        match = FRONTMATTER_PATTERN.match(content)
        if not match:
            return None, "缺少frontmatter"

        try:
            fm = yaml.safe_load(match.group(1))
            if not isinstance(fm, dict):
                return None, "frontmatter格式无效"
            return fm, None
        except yaml.YAMLError as e:
            return None, f"YAML解析错误: {e}"

    def check_frontmatter(self, file_path, content):
        """检查frontmatter完整性"""
        issues = []
        fm, error = self.parse_frontmatter(content, file_path)

        if error:
            issues.append({"type": "frontmatter_missing", "message": error})
            return issues, None

        # 检查必需字段
        for field in REQUIRED_FIELDS:
            if field not in fm or fm[field] is None or fm[field] == "":
                if field == "title" and fm.get("title") == "":
                    issues.append({"type": "frontmatter_empty_title", "message": f"字段 '{field}' 为空"})
                elif field not in fm:
                    issues.append({"type": "frontmatter_missing_field", "message": f"缺少必需字段: {field}"})

        # 检查日期格式
        for date_field in ["created", "updated"]:
            if date_field in fm and fm[date_field]:
                date_val = str(fm[date_field])
                if not DATE_PATTERN.match(date_val):
                    issues.append({"type": "date_format", "message": f"字段 '{date_field}' 格式错误: {date_val}"})

        # 检查status值
        if "status" in fm:
            status = fm["status"]
            if status not in VALID_STATUSES:
                issues.append({"type": "invalid_status", "message": f"无效的status值: {status}"})

        return issues, fm

    def extract_wikilinks(self, content):
        """提取所有wikilink"""
        links = []
        for match in WIKILINK_PATTERN.finditer(content):
            link_text = match.group(1).strip()
            # 处理路径格式如 "topics/page-name"
            if "/" in link_text:
                parts = link_text.split("/")
                link_text = parts[-1]
            links.append(link_text)
        return links

    def check_broken_links(self, file_path, content):
        """检查断链"""
        issues = []
        links = self.extract_wikilinks(content)

        for link in links:
            # 检查链接目标是否存在
            # 链接可能是kebab-case格式
            link_kebab = link.lower().replace(" ", "-")

            # 检查各种可能的文件名
            found = False
            for page_name in self.all_pages:
                if page_name.lower() == link.lower() or page_name.lower() == link_kebab:
                    found = True
                    break

            if not found:
                issues.append({"type": "broken_link", "message": f"断链: [[{link}]]"})

        return issues

    def check_source_basis(self, file_path, content, fm):
        """检查Source Basis部分"""
        issues = []

        # 检查是否包含"待补充"
        if "待补充" in content:
            # 找出具体位置
            lines = content.split('\n')
            for i, line in enumerate(lines, 1):
                if "待补充" in line:
                    issues.append({"type": "source_basis_todo", "message": f"第{i}行存在'待补充'", "line": i})

        return issues

    def check_template_compliance(self, file_path, content, fm):
        """检查模板合规性"""
        issues = []

        if not fm or "type" not in fm:
            return issues

        page_type = fm["type"]
        if page_type not in TEMPLATE_SECTIONS:
            return issues

        required_sections = TEMPLATE_SECTIONS[page_type]
        for section in required_sections:
            # 检查章节标题是否存在（支持不同级别的标题）
            pattern = rf'^##+\s+{re.escape(section)}\s*$'
            if not re.search(pattern, content, re.MULTILINE):
                issues.append({"type": "missing_section", "message": f"缺少标准章节: {section}"})

        return issues

    def check_file(self, file_path):
        """检查单个文件"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
        except Exception as e:
            return [{"type": "read_error", "message": f"读取文件失败: {e}"}]

        all_issues = []

        # 检查frontmatter
        fm_issues, fm = self.check_frontmatter(file_path, content)
        all_issues.extend(fm_issues)

        # 统计
        if fm:
            page_type = fm.get("type", "unknown")
            self.stats["by_type"][page_type] += 1
            status = fm.get("status", "unknown")
            self.stats["by_status"][status] += 1

        # 检查断链
        link_issues = self.check_broken_links(file_path, content)
        all_issues.extend(link_issues)

        # 检查source basis
        source_issues = self.check_source_basis(file_path, content, fm)
        all_issues.extend(source_issues)

        # 检查模板合规性
        template_issues = self.check_template_compliance(file_path, content, fm)
        all_issues.extend(template_issues)

        # 更新统计
        for issue in all_issues:
            if issue["type"].startswith("frontmatter"):
                self.stats["frontmatter_issues"] += 1
            elif issue["type"] == "broken_link":
                self.stats["broken_links"] += 1
            elif issue["type"] == "source_basis_todo":
                self.stats["missing_source_basis"] += 1
            elif issue["type"] == "missing_section":
                self.stats["template_issues"] += 1
            elif issue["type"] == "date_format":
                self.stats["date_format_issues"] += 1
            elif issue["type"] == "invalid_status":
                self.stats["status_issues"] += 1

        return all_issues

    def run(self):
        """运行完整检查"""
        print("=" * 60)
        print("Wiki知识库Lint检查")
        print("=" * 60)

        # 第一步：扫描所有文件
        self.scan_files()

        # 第二步：检查每个文件
        print("\n开始检查文件...")
        file_results = {}

        for i, file_path in enumerate(self.all_files, 1):
            if i % 500 == 0:
                print(f"  已检查 {i}/{len(self.all_files)} 个文件...")

            rel_path = str(file_path.relative_to(WIKI_DIR.parent))
            issues = self.check_file(file_path)

            if issues:
                file_results[rel_path] = issues
                for issue in issues:
                    self.issues.append({
                        "file": rel_path,
                        "type": issue["type"],
                        "message": issue["message"]
                    })

        print(f"\n检查完成，发现 {len(self.issues)} 个问题")

        return file_results

    def generate_markdown_report(self, file_results):
        """生成Markdown格式报告"""
        report_lines = [
            "# Wiki知识库Lint检查报告",
            "",
            f"**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            f"**检查范围**: wiki/ 目录下所有页面",
            "",
            "## 摘要统计",
            "",
            f"- **总文件数**: {self.stats['total_files']}",
            f"- **问题总数**: {len(self.issues)}",
            "",
            "### 按类型分布",
            ""
        ]

        for page_type, count in sorted(self.stats["by_type"].items()):
            report_lines.append(f"- {page_type}: {count}")

        report_lines.extend(["", "### 按状态分布", ""])
        for status, count in sorted(self.stats["by_status"].items()):
            report_lines.append(f"- {status}: {count}")

        report_lines.extend([
            "",
            "### 问题统计",
            "",
            f"| 问题类型 | 数量 |",
            f"|---------|------|",
            f"| Frontmatter问题 | {self.stats['frontmatter_issues']} |",
            f"| 断链 | {self.stats['broken_links']} |",
            f"| 日期格式错误 | {self.stats['date_format_issues']} |",
            f"| 无效状态值 | {self.stats['status_issues']} |",
            f"| 待补充Source Basis | {self.stats['missing_source_basis']} |",
            f"| 模板章节缺失 | {self.stats['template_issues']} |",
            "",
            "---",
            "",
            "## 详细问题列表",
            ""
        ])

        # 按问题类型分组
        issues_by_type = defaultdict(list)
        for issue in self.issues:
            issues_by_type[issue["type"]].append(issue)

        for issue_type, issues in sorted(issues_by_type.items()):
            report_lines.extend([
                f"### {issue_type}",
                "",
                f"共 {len(issues)} 个问题",
                ""
            ])

            # 按文件分组显示
            files_with_issue = defaultdict(list)
            for issue in issues:
                files_with_issue[issue["file"]].append(issue["message"])

            for file_path, messages in sorted(files_with_issue.items())[:50]:  # 限制显示数量
                report_lines.append(f"**{file_path}**")
                for msg in messages[:5]:  # 每文件最多显示5个问题
                    report_lines.append(f"- {msg}")
                if len(messages) > 5:
                    report_lines.append(f"- ... 还有 {len(messages) - 5} 个问题")
                report_lines.append("")

            if len(files_with_issue) > 50:
                report_lines.append(f"*... 还有 {len(files_with_issue) - 50} 个文件 ...*")
                report_lines.append("")

        return "\n".join(report_lines)

    def generate_json_report(self, file_results):
        """生成JSON格式报告"""
        return {
            "generated_at": datetime.now().isoformat(),
            "stats": {
                "total_files": self.stats["total_files"],
                "total_issues": len(self.issues),
                "by_type": dict(self.stats["by_type"]),
                "by_status": dict(self.stats["by_status"]),
                "issues_breakdown": {
                    "frontmatter_issues": self.stats["frontmatter_issues"],
                    "broken_links": self.stats["broken_links"],
                    "date_format_issues": self.stats["date_format_issues"],
                    "status_issues": self.stats["status_issues"],
                    "missing_source_basis": self.stats["missing_source_basis"],
                    "template_issues": self.stats["template_issues"]
                }
            },
            "issues": self.issues,
            "file_results": file_results
        }


def main():
    checker = LintChecker()
    file_results = checker.run()

    # 生成报告
    print("\n生成报告...")

    # Markdown报告
    md_report = checker.generate_markdown_report(file_results)
    md_path = OUTPUT_DIR / "lint-report-2026-05-12.md"
    with open(md_path, 'w', encoding='utf-8') as f:
        f.write(md_report)
    print(f"  Markdown报告: {md_path}")

    # JSON报告
    json_report = checker.generate_json_report(file_results)
    json_path = OUTPUT_DIR / "lint-report-2026-05-12.json"
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(json_report, f, ensure_ascii=False, indent=2)
    print(f"  JSON报告: {json_path}")

    # 打印摘要
    print("\n" + "=" * 60)
    print("检查摘要")
    print("=" * 60)
    print(f"总文件数: {checker.stats['total_files']}")
    print(f"问题总数: {len(checker.issues)}")
    print(f"  - Frontmatter问题: {checker.stats['frontmatter_issues']}")
    print(f"  - 断链: {checker.stats['broken_links']}")
    print(f"  - 日期格式错误: {checker.stats['date_format_issues']}")
    print(f"  - 无效状态值: {checker.stats['status_issues']}")
    print(f"  - 待补充Source Basis: {checker.stats['missing_source_basis']}")
    print(f"  - 模板章节缺失: {checker.stats['template_issues']}")


if __name__ == "__main__":
    main()
