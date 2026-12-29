---
where: 直播 › 连接
icon: Broadcast
edition: pro
keywords: Twitch CHZZK SOOP YouTube Kick Toonation Bilibili 哔哩哔哩 登录 账号 打赏 聊天 联动 星气球 醒目留言
related: 09-interactions, 51-discord-friends, 45-go-live
---
# 连接直播账号

让 Avatar Live 接收你直播间里的打赏、聊天和订阅。登录一次，之后会自动连接。

## 登录 {#connect}

1. 在快捷栏打开 {icon:Broadcast} 直播，点按“连接”。
2. 点按直播平台的圆形图标把它打开。点按名称可以打开该平台的设置。

    ![连接页](img/g-130.png#3x4)

3. 在浏览器打开的页面里，用直播账号登录并点按允许。
4. 回到应用，确认显示已连接。

YouTube 打开后，点按名称进入，再点按“使用 Google 登录”。出现验证码后，依次点按“复制”和“打开 Google”，把验证码粘贴到打开的页面里。

显示已连接后，就可以设置[对打赏和聊天做出反应](09-interactions.md)。

> 🔒 CHZZK 和 SOOP 的登录经由 Avatar Live 服务器完成连接，服务器上不保留。登录信息保存在这台电脑上。连接 Kick 后，登录令牌和频道信息会保存在 Avatar Live 服务器上，其中令牌会加密保存。在所有已连接的电脑上断开连接后，这些信息将被删除。[隐私政策](legal-privacy.md)

## 各平台能接收的内容 {#platforms}

| 平台 | 接收内容 |
|---|---|
| CHZZK | 聊天、打赏、订阅 |
| SOOP | 聊天、星气球、广告气球、视频气球、贴纸、订阅、礼物、挑战任务 |
| Twitch | 聊天、频道积分、订阅、Bits、关注、突袭、热度列车、悄悄话 |
| Kick | 订阅、订阅赠送、频道积分、KICKs。不接收聊天。 |
| YouTube {beta} | 聊天、超级留言、会员 |
| Bilibili {beta} | 弹幕聊天、礼物、醒目留言、舰长 |
| Toonation | 打赏 |

Douyin 暂时还不能使用。

## 不登录而填密钥的地方 {#keys}

- Toonation：从 Toonation 提醒框挂件的地址里复制密钥，填到“提醒密钥”，点按“保存”。
- YouTube：如果“使用 Google 登录”不行，可以填“API 密钥”使用。“视频”里填正在直播的视频地址。YouTube 每天可查询的量有限，直播时间长了，可能会停止接收聊天和打赏。
- Bilibili：选择网页弹幕，填入直播间号或地址。如果昵称被打码显示，再填上“Cookie”。要使用官方的 Open Live，访问密钥 ID、访问密钥 Secret、应用 ID、身份码缺一不可。

## 各版本支持的功能 {#editions}

直播账号连接和反应在 {pro} 中可用。{basic} 只能在另外购买的房间的聊天面板上显示聊天。

## 出问题时 {#trouble}

- 提示需要重新登录：把该平台关掉再打开，然后登录。
- SOOP 提示直播未开启：开播后稍等片刻会自动连接。
- Twitch 的“接收悄悄话”改不了：只能在登录前更改。
- 提示端口被其他程序占用：重启电脑，先打开 Avatar Live。
- 已连接却没有反应：看看“最近事件”里有没有打赏或聊天。有的话，请检查[反应设置](09-interactions.md#test)。
