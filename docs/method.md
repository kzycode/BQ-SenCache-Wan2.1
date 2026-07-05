# 方法说明：从 SenCache 到 BQ-SenCache Controller

## 1. Wan2.1 baseline

Wan2.1-T2V-1.3B 的视频扩散推理需要进行多步 denoising。每一步都输入当前 noisy latent、timestep 和 prompt embedding，并完整调用 denoiser 得到 noise / velocity prediction。

这种方式质量可靠，但计算开销高。

## 2. 普通 cache 的问题

固定间隔 cache 可以减少 forward 次数，但它无法判断当前 step 是否敏感，也无法适配不同 prompt。复杂运动、多主体或细节阶段过度复用可能导致画面漂移、运动不稳定或细节下降。

## 3. SenCache

SenCache 使用 sensitivity-aware 机制估计 denoiser output 的变化。如果预测变化较小，则复用 cache；如果变化较大，则 refresh forward。

它解决的是局部问题：当前 timestep 是否适合 cache。

## 4. BQ-SenCache Controller

BQ-Controller 解决的是全局推理控制问题：在有限时间预算下，如何动态管理速度、质量和稳定性。

控制器输入：

- prompt difficulty
- timestep region
- cache streak
- runtime budget
- SenCache sensitivity score

控制器输出：

- reuse
- refresh
- forced refresh
- trace log

当前版本采用 rule-based controller，优点是训练无关、可解释、易接入。
