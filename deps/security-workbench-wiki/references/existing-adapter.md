# 既有看板：适配而不重写

如果用户已经满意现有系统与数据格式，先读当前README、模型、构建器和维护契约；不要为了使用新模板迁移全部schema。通用模板只服务新空间。

```bash
python3 scripts/workbench.py adopt ROOT --model model.json --builder build.py \
 --semantic-files programme_profiles.py,evidence_facts.py,framework_status.py,shared_progress.py
```

此命令只添加`.security-workbench`配置/资料注册、inbox、sources和WORKBENCH-MAINTENANCE.md；不改HTML、模型、原生规则或进展。命令参数按目标实际文件调整，不要求所有看板采用这些名称。

## 维护回路

1. `ingest ROOT ...`按内容归档；`context ROOT --domain ...`取得相关能力与工作，读取原件和当前同主题证据。
2. `checkpoint ROOT --summary "本轮范围"`保留既有模型、页面、语义文件和progress等更新前副本。
3. 按目标原格式更新受影响事实与工作，不让全局Skill存放企业路径、事实或秘密。
4. 使用既有构建器和QA；保留原来的稳定ID及浏览器跟进key。记录`existing-receipt --checkpoint ID --summary ...`，让前后文件摘要可查。
5. `review-existing ROOT SRC-id --summary "实际阅读与更新范围"`记录原模式下已消化状态和变更摘要；不得未读原件就标记。若缺必要授权，只登记与提出具体卡点，不重写数据。

## 常见Python看板的文件分工

- `source-model.json`：冻结技术风险/规则/源快照。不能因“重新build”悄悄追随别的项目最新文件。
- `programme_profiles.py`：宏观能力的当前进展、缺口、下一步和四维阶段。
- `evidence_facts.py`：事实出处、日期、成果、源路径与摘要。
- `framework_status.py`：体系/板块的高层摘要。
- `shared_progress.py`：共用措施现状与跨域范围。
- `progress.json`：已明确填报与验收，沿既有合同合并。
- 发布专用模块/回执：精确记录启用/暂停规则ID、等级、路由与统计时间，不能把日期换成构建当天。
- `index.html`有时同时嵌技术模型和进展模型：只更新一侧会造成矩阵正确、首页过期；都需回读验证。

不能只补一个事实对象，首页/成果/共用措施还保留旧“全停用”或旧PoC叙述。搜索主题相关叙述并按真实范围同步；同时核对未涉及产品、旧跟进和暂停项不变。

## 最小验收

更新前后受影响领域、规则ID/等级/投递、证据日期、覆盖n/m、成果台账一致；未涉及对象深度相等。检测上线只推进对应监控工作，不自动完成管理、预防或正式验收。真实历史日志、私有配置不要复制进通用模板。

配置与生成物可能由主会话并行修改；检查前后Hash，遇到变化先重读合并，不能拿旧model覆盖新上线事实。此适配入口不授权云端API操作、定时巡检或发送通知。
