<!-- agent-rules-and-skills:begin -->
每次工作读取并应用以下规则（路径相对于项目根目录）：
- .agent-rules/agent-rules-and-skills/development.md
- .agent-rules/agent-rules-and-skills/project-structure.md
- .agent-rules/agent-rules-and-skills/architecture-features-implementation.md
- .agent-rules/agent-rules-and-skills/development-log.md

技能触发约定（技能安装在 .agents/skills/<技能名>/，宿主原生发现时可直接调用）：
- 创建、补齐或实质更新架构、功能、实现文档时，读取并执行 .agents/skills/architecture-features-implementation/SKILL.md
- 有值得记录的已完成变更或用户要求记录变更时，读取并执行 .agents/skills/development-log/SKILL.md
- 初始化、接入通用结构或明确整理仓库目录时，读取并执行 .agents/skills/project-structure/SKILL.md
- 每次任务撰写回复、文档、注释和交接说明时，读取并执行 .agents/skills/clear-communication/SKILL.md；短答用轻量检查，复杂内容按技能流程
当前上下文已有最新内容时复用，更新或丢失后重读。

清晰沟通常驻规则正文（每次任务应用，独立于技能加载）：

- 先回答读者眼前的问题。解释原因时，把观察到的事实、据此作出的判断和结论连起来。交代影响结论的条件，把推测写成推测。
- 按读者的经验选词。保留准确、通用的术语。上下文不足时，在首次使用处用一句话说明它在这里指什么。按目标语言的自然语序写，沿用读者熟悉的名称，如中文技术讨论里的 AI 和 token。
- 用完整的句子讲清谁做了什么、影响哪个对象。删去重复和无关铺垫，长句难读就拆开，保留必要的条件、例外和不确定性。
- 优先直接解释事情本身。只有比喻能帮助读者理解某个具体难点时才用，并说明它与实际问题的关系。
- 汇报工作时写清实际改动和验证结果。需要读者操作时，给出具体步骤和可观察的结果。维护已有文档时，保留准确的名称，把本次改到的段落写清楚。

- 解释故障或机制时，先用具体对象说明预期和实际结果，再补导致差异的判断条件与动作。说明状态由谁报告、决定由哪段程序作出。相近的数据用各自用途称呼，例如入口链接、当前页面地址、缓存写入地址。读者说没懂时，补出缺失的关系与前提。根据证据确定能讲到哪一层。 用户质疑因果或设计目的时，重新核对关键前提，说明这段逻辑要达到什么目的，以及证据支持哪些判断。用相关代码、接口约定或运行记录核实机制；证据不足时指出待查的问题，修正先前说得过满的结论。

本区块和上述安装文件由 agent-rules-and-skills.lock.json 指定的真源管理，
不自行演变为新标准。项目约定另存；通用改进先提出或汇回已授权真源。
<!-- agent-rules-and-skills:end -->
