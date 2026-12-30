---
icon: License
keywords: price Basic Pro upgrade activation order number PC transfer copyright commercial use streaming NDI Spout2 open source
related: 02-install, 08-rooms, 93-updates-and-backup
---
# Editions and licenses

Usage rights for Avatar Live itself, third-party tools, and your avatars or props are governed separately.

## Editions {#editions}

| Feature | Basic | Pro |
|---|---|---|
| Usage scope | Personal and private use | Streaming, publishing videos, and commercial use |
| Price | ¥1,990 | ¥6,990 |
| Tracking, Avatar Menu, Wind and gravity (PhysBones) | Supported | Supported |
| OBS, Virtual camera, VRChat OSC, Stream Deck, MCP | Supported | Supported |
| Basic screen effects | Supported | Supported |
| Photo saving · Capture broadcast | Up to 1080p | Up to 8K |
| Maximum output | 1080p (2714×762 at 32:9) | 4K (5120×1440 at 32:9) |
| Watermark | Shown | None |
| Held controller poses (9 controller types) | — | Supported |
| Posing, Pose library, Motion Sequencer, Motion Player | — | Supported |
| Photo editor and Video editor | — | Supported |
| Dressing, colors, body shape (beta) | — | Supported |
| Objects and extra screen-share sources (including images and text) | — | Supported |
| Multiple avatars and Studio cameras | — | Supported |
| Remote sessions, MP4 recording, Capture shared screen | — | Supported |
| Additional screen effects | — | Supported |
| Broadcast integration and Simple setup (beta) | — | Supported |
| Node editor (beta) | View only | Supported |
| Built-in rooms, My rooms (FBX), and room editing | — | Supported |
| DLC room packs | Sold separately | Sold separately |

Prices and sales terms follow the BOOTH product page.

OBS and camera output include Spout2, NDI, and Virtual camera. Basic screen effects refer to Post-processing; additional screen effects refer to Advanced post-processing, Photo filters, and Ambient occlusion. MCP can be connected on Basic as well, though Pro-only capabilities (such as editing node graphs or Pro lighting) require Pro.

## Activation and upgrades {#activation}

- Each license is for one user on one PC.
- An internet connection is required for activation and license verification.
- Self-service transfer to another PC is available once; additional transfers are reviewed upon request.
- Basic → Pro: After buying the upgrade, enter the code under Settings › License › Enter another code.
- Buying during a trial: Enter your license code under Settings › License › Enter another code.
- DLC room packs: Enter your BOOTH order number in the same Enter another code field. Your license stays unchanged and that PC gains download access to the room pack. Transfer to another PC is available once.

Redistributing, renting, sharing, or modifying the software or license codes, or circumventing their protection, is prohibited. See the [Terms of Use](legal-terms.md) for full details.

## NDI {#ndi}

NDI® is a registered trademark of Vizrt NDI AB. [Official NDI website](https://ndi.video/)

An external technology used to transmit video over a network.

- The NDI Runtime bundled with Avatar Live is governed by the NDI SDK license.
- The full license text is available inside the app folder at `AvatarLive_Data/Plugins/x86_64/Processing.NDI.Lib.Licenses.txt`.
- [NDI Tools](https://ndi.video/tools/) is downloaded separately and is not bundled with Avatar Live.
- [DistroAV](https://github.com/DistroAV/DistroAV) for OBS is an independent project governed by its own license.

[NDI SDK licensing terms](https://docs.ndi.video/all/developing-with-ndi/sdk/licensing) · [How to connect NDI](42-another-pc.md)

## Spout2 {#spout2}

An external technology for sharing video frames between applications on the same Windows PC.

- [KlakSpout](https://github.com/keijiro/KlakSpout), used for Avatar Live's Spout2 integration, is released under the Unlicense. See the third-party notices bundled with the app for the full text.
- The [OBS Spout2 Capture plugin](https://github.com/Off-World-Live/obs-spout2-plugin) is installed separately and is governed by the GPL v2 license.
- Purchasing Avatar Live does not transfer the copyright in the OBS plugin or any separate rights to it.

[How to connect Spout2](41-obs.md)

## VB-CABLE {#vb-cable}

A separate virtual audio driver developed by [VB-Audio Software](https://vb-audio.com/Cable/).

- VB-CABLE is donationware; usage, distribution, and licensing terms are set by VB-Audio.
- The in-app install button runs VB-Audio's original driver installer. It is not a driver developed by Avatar Live.
- Check the [VB-Audio official licensing page](https://vb-audio.com/Services/licensing.htm) for licensing and donation terms.
- Purchasing Avatar Live or upgrading to Pro does not include a separate license for VB-CABLE.

## Avatars and props {#avatars}

Rights to avatars, outfits, textures, shaders, poses, and 3D props belong to their respective original creators.

Before using any asset in a broadcast or video, verify each creator's terms on the following points:

| Consideration | What to check in the creator's terms |
|---|---|
| Streaming and publishing videos | Whether broadcasting and commercial use are permitted. |
| Modifying or converting files | Rules governing edits and format conversions. |
| Remote session transmission | Whether sending data to another PC and temporary caching are allowed. |
| Providing to others | Whether redistribution or sharing with third parties is permitted. |

Always check each original creator's rights and license terms before using avatars or props. You are responsible for obtaining any required permissions and complying with those terms.

Purchasing or using Avatar Live does not substitute for permission to use third-party content. Avatar Live and its developers accept no liability for any infringement of rights or disputes arising from your use, modification, transmission, or distribution of content.

## NiloToon compatible shader (independent implementation based on MIT open source) {#nilotoon}

Avatar Live does not bundle or redistribute the commercial NiloToon Pro asset. To render NiloToon-style avatars in URP without requiring a separate paid shader license, Avatar Live includes an independent compatible shader forked and adapted from the MIT-licensed [UnityURPToonLitShaderExample](https://github.com/ColinLeung-NiloCat/UnityURPToonLitShaderExample) open-source example.

- Rendering appearance, special parameters, and features may differ from commercial NiloToon Pro or original applications, and Avatar Live is not officially affiliated with or endorsed by the original author.
- Avatar Live plans to replace this compatibility shader with its own original shader, BobbyToon, in a future release.
- Compatibility with `.meligo`, `.vsfavatar`, `.warudo`, `.vrm`, `.glb`/`.gltf` formats and PotaToon is an independent implementation for interoperability. All trademarks and product names belong to their respective owners, and some shaders, physics, or components may differ from the original applications.
- Attribution: `Copyright (c) 2020 ColinLeung-NiloCat` (MIT License). See `THIRD_PARTY_NOTICES.md` bundled with the app for the full license text.

## Open source and independence {#open-source}

Included open-source components remain subject to their respective licenses; refer to the notices bundled with Avatar Live and Avatar Exporter.

Avatar Live and Avatar Exporter are independent products of Curious Bobby Co. They do not distribute VRChat SDK, NDMF, Modular Avatar, or VRCFury, are not official or endorsed products of those developers, and do not connect to VRChat accounts or servers.

## Experimental features {#experimental}

Features marked experimental in the app may behave differently depending on your hardware and environment. Review hardware requirements and [What's supported](12-troubleshooting.md#support) before purchasing.

## Related documents {#documents}

[Terms of Use](legal-terms.md) · [Privacy Policy](legal-privacy.md) · [Refund Policy](legal-refund.md) · [Seller Information](legal-seller.md)
