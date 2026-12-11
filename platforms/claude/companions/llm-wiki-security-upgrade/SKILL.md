---
name: llm-wiki-security-upgrade
description: 从 llm-wiki-security-workbench 仓库升级已安装的安全工作台版 Skill。用于更新安全看板编译器和模板、Wiki 工作流及参考文档。
---

# 升级 LLM Wiki 安全工作台版

定位用户当前使用的安全工作台版 Skill 目录。默认是 Claude Code 的 `~/.claude/skills/llm-wiki-security-workbench` 或 Codex 的 `~/.codex/skills/llm-wiki-security-workbench`。先读目标目录 `SKILL.md` 核对版本和名称。自定义安装路径使用用户实际的 Skill 目录。

```bash
release_dir=$(mktemp -d)
git clone --depth 1 https://github.com/xwtro0tk1t-cloud/llm-wiki-security-workbench.git "$release_dir/source"
```

从已检出的官方版本运行下列命令之一。将 `--target-dir` 替换为实际安装路径。

```bash
bash "$release_dir/source/install.sh" --upgrade --platform claude --target-dir "$HOME/.claude/skills/llm-wiki-security-workbench"
bash "$release_dir/source/install.sh" --upgrade --platform codex --target-dir "$HOME/.codex/skills/llm-wiki-security-workbench"
```

回读安装目录的 `SKILL.md`、`references/security-dashboard.md`，运行安装目录中 `deps/security-workbench-wiki/scripts/workbench.py --help`。用户工作目录、看板和数据通过本地工作流维护，升级目标是 Skill 安装目录。需要可选提取器时，按用户需求显式加入 `--with-optional-adapters`。
