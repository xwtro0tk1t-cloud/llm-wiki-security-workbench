# 安全看板、模板与更新

安全看板使用结构化模型管理安全领域、能力、风险和证据。LLM Wiki 同时保留会话归档、工作台账和周报。可以让知识库和安全看板位于同一个工作目录下的两个子目录，各自有入口与数据。

## 从内置模板创建看板

先确认工作目录、读者、规划范围和现有看板入口。已有实例先按[既有看板适配](../deps/security-workbench-wiki/references/existing-adapter.md)识别其模型和构建器。首次创建时，使用新目录。

从仓库或已安装 Skill 目录运行以下命令。

```bash
python3 deps/security-workbench-wiki/scripts/workbench.py init "$WORKSPACE/security-dashboard" --title "企业安全工作看板"
python3 deps/security-workbench-wiki/scripts/workbench.py health "$WORKSPACE/security-dashboard"
```

打开工作目录下 `security-dashboard/index.html`。首屏显示未录入企业现状，默认模板提供四个体系、八个板块、25 个领域、104 项能力和 565 项待评估风险。模板中的数字是目录规模，首页的已覆盖风险需要独立证据。

常用请求可以直接交给 Skill，例如「按我们的安全规划新建看板，首页给管理层看成果和阻塞，领域页保留风险和证据」。要把周报和原件纳入 Wiki，使用[工作复盘](work-review.md)及[会话与工作树归档](work-capture.md)。会话中的计划或总结纳入安全进展前，核对证据及适用范围。

## 制作团队模板

从干净模板生成可编辑 JSON。按业务规划调整体系、板块、领域、能力、工作、控制和风险。已有 ID 尽量复用，新 ID 保持稳定，领域 ID 使用小写字母、数字和连字符。当用户没有现成布局时，先确认受众、首页优先信息和常用筛选。需要改界面时，在自己的源码副本里修改 `assets/ui/` 下的 HTML、CSS 和 JavaScript，再用示例组织预览。

```bash
python3 deps/security-workbench-wiki/scripts/workbench.py template "$WORKSPACE/security-starter.json"
# 编辑上一步生成的 JSON，然后在一个新目录验证
python3 deps/security-workbench-wiki/scripts/workbench.py init "$WORKSPACE/template-preview" --starter "$WORKSPACE/security-starter.json"
python3 deps/security-workbench-wiki/scripts/workbench.py health "$WORKSPACE/template-preview"
```

已有干净 JSON 可在 `template` 命令传入 `--from-starter`，校验后保存新模板。模板只记录规划结构，实际账号、资产、规则、资料和证据留在工作区实例。分享前同时核对自由文本和资源文件。

## 更新已有看板

按[增量更新与模型契约](../deps/security-workbench-wiki/references/incremental-model.md)登记资料、提取带定位的事实，然后按现有 `base_revision` 更新对应工作、能力和风险。使用 `apply` 提交、`health` 核对，并回读生成页面。采用自定义模型的已有看板按[适配流程](../deps/security-workbench-wiki/references/existing-adapter.md)调用原构建器。

## 更新 Skill

将发布仓库检出到单独目录，再从该目录运行下面命令。目标路径使用实际安装位置。

```bash
git clone https://github.com/xwtro0tk1t-cloud/llm-wiki-security-workbench.git
cd llm-wiki-security-workbench
bash install.sh --upgrade --platform codex --target-dir "$HOME/.codex/skills/llm-wiki-security-workbench"
```

Claude Code 可从同一仓库使用 `--platform claude`，也可以在已安装此版本后使用 `/llm-wiki-security-upgrade`。升级读取发布版的模板、编译器和维护说明。已有看板继续从自己的工作目录读取数据，应用新模板时先在新目录预览。
