# 🐱 Cat Did Not Knock the Mug

一只猫坚决不承认自己推了杯子——但它每隔几秒就推一下。
你控制桌子右边的猫爪，把杯子推回去，别让它掉下桌。

单文件 HTML5 Canvas 小游戏，无外部资源、无需构建，打开就能玩。

## 玩法

- **按住蓄力、松开推爪**：空格 / 鼠标 / 触摸 / 屏幕按钮都可以。
- 推太轻，杯子还是会被猫推下右桌边；推太猛，杯子会从左边掉下去。
- 杯子越靠近桌边时救回，**完美救援**奖励分越高（最高 +100）。
- 存活持续得分；每 25 秒升一关：猫推得更勤、更用力，2 关起还会起风。
- 杯子带摩擦、晃动和掉落物理；3 条命用完结算。
- `P` 暂停，`R` 重开。

## 运行

直接用浏览器打开 `game/index.html`，或用自带脚本起本地服务：

```bash
python3 main.py            # http://127.0.0.1:8765
python3 main.py --port 9000
python3 main.py --check    # 只校验文件完整性，不起服务
```

## 结构

```
.
├── LICENSE                  # MIT
├── README.md
├── main.py                  # 本地服务 + 完整性自检
├── game/
│   └── index.html           # 游戏本体（单文件，内嵌 CSS/JS）
└── transcripts/
    └── session.md           # 创作过程记录
```

## License

MIT，见 [LICENSE](LICENSE)。

[![make.fun](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22)
[![rank](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22/huangdexian7-crypto/cat-did-not-knock-the-mug/rank.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22)
[![reward](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22/huangdexian7-crypto/cat-did-not-knock-the-mug/reward.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22)
