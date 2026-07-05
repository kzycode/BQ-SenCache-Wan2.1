# 平台提交文本模板

## 作品标题（≤80字）

BQ-SenCache：面向 Wan2.1 视频生成的动态缓存控制器

## 作品简介（≤300字）

本作品围绕视频扩散模型推理成本高的问题，在 Wan2.1-T2V-1.3B 与 SenCache 的基础上，设计了一个训练无关的 Budget-Quality Cache Controller。SenCache 负责基于 sensitivity 判断局部 timestep 是否适合复用，本项目进一步加入 prompt 难度、timestep 区域、连续缓存次数和时间预算等全局状态，将 cache 从单点复用策略扩展为可解释、可记录、可调度的推理控制流程。系统包含 baseline、SenCache 与 BQ-Controller 三组对比脚本，并保存环境、运行和 controller trace 日志，便于复现与答辩展示。

## 说明文档正文

可直接使用 `docs/method.md` 和 `docs/controller_design.md` 的内容，或把两者合并后粘贴到平台“说明文档”。
