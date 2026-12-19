#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Topic 03 句式库生成脚本：数据 -> calls/phrases.html

为什么不手写 90 个短语块：数量与分组（15×6 = 90）是验收硬指标，
写成数据再渲染可以保证分类闭合、组内计数与 id 唯一；生成结果直接提交静态文件。

运行：python tools/build_calls_phrases.py
"""
import io
import os
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'calls', 'phrases.html')

# (key, 中文标题, 英文副标题, [(id, en, cn, tag_class, tag_label)])
GROUPS = [
    ('opening', '开场与转接', 'Opening & Transfer', [
        ('c1', 'Hello, this is Lin Tao from Brightline Lighting. Could I speak to Mr. Weber, please?', '您好，我是明辉照明的林涛。请问 Weber 先生在吗？', '', '中性'),
        ('c2', 'Speaking — how can I help?', '我就是，请问有什么事？', '', '中性'),
        ('c3', 'May I ask who\'s calling?', '请问是哪位？', 'tag--formal', '偏正式'),
        ('c4', 'I\'m calling about the 36W panel quotation we sent on Monday.', '我打电话是想跟进周一发的 36W 面板报价。', '', '中性'),
        ('c5', 'Is now a good time to talk? It\'ll take about five minutes.', '现在方便说话吗？大约五分钟。', '', '中性'),
        ('c6', 'If you\'re in a meeting, I can call back — would 16:00 or tomorrow 09:00 CET be better?', '如果您在开会，我可以稍后再打——今天 16 点或明天 9 点（CET）哪个方便？', 'tag--friendly', '友好'),
        ('c7', 'Could I speak to someone in purchasing, please?', '请问能帮我转采购吗？', '', '中性'),
        ('c8', 'Let me put you through. Could you hold for a moment?', '我帮您转接，请稍等片刻。', '', '中性'),
        ('c9', 'I\'m afraid Mr. Weber is in a meeting. Would you like to leave a message, or shall I ask him to call you back?', 'Weber 先生在开会。您要留言，还是我请他给您回电？', '', '中性'),
        ('c10', 'Could you tell him Lin Tao called about the 36W quotation? My number is +86 574 5550 1234.', '请转告他林涛来电，关于 36W 报价。我的电话是 +86 574 5550 1234。', '', '中性'),
        ('c11', 'Thanks for calling back — I got your message.', '谢谢您回电，我收到留言了。', 'tag--friendly', '友好'),
        ('c12', 'Sorry, I think we have a bad line. Could you say that again?', '抱歉，线路不太好，您能再说一遍吗？', '', '中性'),
        ('c13', 'Before we start, could you confirm your company name for the record?', '开始前，能确认一下您的公司名吗？我记一下。', 'tag--formal', '偏正式'),
        ('c14', 'Thanks for taking the call. I\'ll keep it short.', '谢谢您接电话，我尽量简短。', 'tag--friendly', '友好'),
        ('c15', 'I\'ll call you back in ten minutes if we get cut off.', '如果断了，我十分钟后给您回电。', '', '中性'),
    ]),
    ('clarity', '听辨确认', 'Clarity Checks', [
        ('c16', 'Sorry, I didn\'t catch that. Could you repeat the model number?', '抱歉没听清，能重复一下型号吗？', '', '中性'),
        ('c17', 'Could you spell that for me, please?', '能拼一下吗？', '', '中性'),
        ('c18', 'Would you mind speaking a little more slowly? The line isn\'t very clear on my side.', '您能说慢一点吗？我这边线路不太清楚。', '', '中性'),
        ('c19', 'Let me read that back: 1,500 pieces, not 500 — is that right?', '我复述一下：1,500 只，不是 500——对吗？', '', '中性'),
        ('c20', 'Was that fifteen or fifty?', '您说的是 15 还是 50？', '', '中性'),
        ('c21', 'Was that thirteen or thirty?', '是 13 还是 30？', '', '中性'),
        ('c22', 'Is that "B" for Bravo, or "P" for Papa?', '是 Bravo 的 B，还是 Papa 的 P？', '', '中性'),
        ('c23', 'Let me check the email: p dot weber at nordlicht dash gmbh dot com — is that right?', '我核对一下邮箱：p 点 weber at nordlicht 横线 gmbh 点 com——对吗？', '', '中性'),
        ('c24', 'So that\'s 30% deposit and 70% before shipment. Correct?', '也就是 30% 定金、70% 发货前付清，对吗？', '', '中性'),
        ('c25', 'Could you repeat it from "lead time"? The last part cut out.', '能从 "lead time" 那句再说一遍吗？最后一段断了。', '', '中性'),
        ('c26', 'Was that 25 days or 20 days?', '您说的是 25 天还是 20 天？', '', '中性'),
        ('c27', 'Could you explain that in another way?', '能换个说法解释一下吗？', '', '中性'),
        ('c28', 'What do you mean by "back order", exactly?', '您说的 back order 具体指什么？', '', '中性'),
        ('c29', 'Sorry, I\'m not sure I understood — do you mean the 24W or the 36W version?', '抱歉我不确定理解对了——您是指 24W 还是 36W 版本？', '', '中性'),
        ('c30', 'Let me email you a short summary so we both have it in writing.', '我发一封简短小结，双方都有书面记录。', 'tag--formal', '偏正式'),
    ]),
    ('schedule', '预约与改期', 'Scheduling', [
        ('c31', 'Would Tuesday 10:00 CET or Wednesday 14:00 CET suit you better?', '周二 10 点（CET）或周三 14 点（CET），哪个更合适？', '', '中性'),
        ('c32', 'That\'s 10:00 your time and 17:00 in Shenzhen — I\'ll send a calendar invite.', '即您那边 10 点、深圳 17 点——我发日历邀请。', '', '中性'),
        ('c33', 'Could we book 30 minutes for a call on Thursday?', '周四能约 30 分钟通话吗？', '', '中性'),
        ('c34', 'I\'ll send the link and the agenda before the end of the day.', '今天下班前我把链接和议程发您。', '', '中性'),
        ('c35', 'Do you prefer Zoom, Teams, or a normal phone call?', '您更习惯 Zoom、Teams，还是普通电话？', '', '中性'),
        ('c36', 'Could you accept the invite so I know the time is blocked?', '能接受一下邀请吗？我好确认时间已占上。', '', '中性'),
        ('c37', 'Just a reminder about our call tomorrow at 10:00 CET.', '提醒一下，我们明天 10 点（CET）通话。', 'tag--friendly', '友好'),
        ('c38', 'Something has come up — could we move our call to Friday 11:00 CET?', '临时有事——能把通话改到周五 11 点（CET）吗？', '', '中性'),
        ('c39', 'No problem at all. Would Thursday 15:00 CET work instead?', '完全没问题。改到周四 15 点（CET）可以吗？', 'tag--friendly', '友好'),
        ('c40', 'If your calendar is tight, would a 15-minute call be easier?', '如果您日程紧，改成 15 分钟通话会不会更方便？', 'tag--friendly', '友好'),
        ('c41', 'If that time doesn\'t suit, let me know two windows and I\'ll work around them.', '那个时间不合适的话，告我两个您方便的时间段，我配合。', '', '中性'),
        ('c42', 'I\'m in Shenzhen (UTC+8), so I\'ll write the time zone in every email.', '我在深圳（UTC+8），所以每封邮件都会写清时区。', '', '中性'),
        ('c43', 'Could we keep this slot and make it a weekly 20-minute check-in?', '能固定这个时段，做每周一次 20 分钟碰头吗？', '', '中性'),
        ('c44', 'The EU switches to summer time on the last Sunday of March — after that, 10:00 CEST is 16:00 here.', '欧盟 3 月最后一个周日切夏令时——之后 10 点（CEST）是这边 16 点。', '', '中性'),
        ('c45', 'I\'ll call you at 10:00 CET — if I can\'t reach you, I\'ll try once more at 10:15.', '我 10 点（CET）打给您，没接通的话 10:15 再试一次。', '', '中性'),
    ]),
    ('meeting', '视频会议', 'Video Meetings', [
        ('c46', 'Can everyone hear me? And is my screen visible?', '大家能听到吗？屏幕看得到吗？', '', '中性'),
        ('c47', 'Thanks for joining. We have 30 minutes, and the agenda is on the screen.', '谢谢参加。我们有 30 分钟，议程在屏幕上。', '', '中性'),
        ('c48', 'Let\'s start with the quotation, then lead time, and leave 10 minutes for questions.', '先看报价，再看交期，最后留 10 分钟问答。', '', '中性'),
        ('c49', 'Before we start, could you introduce who\'s on the call?', '开始前，能介绍一下参会的人吗？', '', '中性'),
        ('c50', 'Ms. Tan, would you like to start with the testing results?', 'Tan 女士，要不您先讲测试结果？', 'tag--friendly', '友好'),
        ('c51', 'Sorry to jump in — could I add one point before we move on?', '抱歉打断一下——继续之前我能补一点吗？', '', '中性'),
        ('c52', 'Let me come back to that in a moment — it\'s the next item on the agenda.', '这个我稍后回到——它是议程下一项。', '', '中性'),
        ('c53', 'Can I pause you there? I\'d like the team to confirm this one.', '先停一下可以吗？这点我想让团队确认一下。', '', '中性'),
        ('c54', 'I\'ll put the link in the chat so everyone has it.', '我把链接发在聊天区，大家都能拿到。', '', '中性'),
        ('c55', 'You\'re on mute, Mr. Weber — we can\'t hear you.', 'Weber 先生，您静音了，我们听不到。', '', '中性'),
        ('c56', 'Sorry, you broke up. Could you repeat the part about the delivery date?', '抱歉您那边断了，交期那段能再说一遍吗？', '', '中性'),
        ('c57', 'We\'re running short on time — can we take that offline and follow up by email?', '时间不多了——这点我们会后单独沟通、用邮件跟进可以吗？', '', '中性'),
        ('c58', 'To summarise what we agreed: MOQ 300, price valid to 25 March, samples ship Friday.', '总结一下已达成的：起订量 300，报价有效期到 3 月 25 日，样品周五发。', '', '中性'),
        ('c59', 'I\'ll send the minutes today — please correct anything I\'ve got wrong within 24 hours.', '我今天发纪要——有记错的请在 24 小时内纠正。', '', '中性'),
        ('c60', 'Thanks everyone — I\'ll share the action list in the next hour.', '谢谢各位，我一小时内发出行动项清单。', 'tag--friendly', '友好'),
    ]),
    ('minutes', '纪要与待办', 'Minutes & Actions', [
        ('c61', 'Attendees: Mr. Weber and Ms. Tan (Nordlicht), Lin Tao and Anna Chen (Brightline).', '参会人：Nordlicht 的 Weber 先生、Tan 女士；明辉照明的林涛、Anna Chen。', '', '中性'),
        ('c62', 'Decisions: 36W panel at USD 12.40 per piece, FOB Ningbo, 500 pcs for the first order.', '决定：36W 面板 12.40 美元/只，FOB 宁波，首单 500 只。', '', '中性'),
        ('c63', 'For the record: price validity ends on 25 March.', '书面确认：报价有效期到 3 月 25 日。', 'tag--formal', '偏正式'),
        ('c64', 'Action items: I\'ll send two samples to your Guangzhou office by Friday.', '待办：我周五前寄两只样品到您广州办公室。', '', '中性'),
        ('c65', 'Your action: confirm the quantity by 20 March so we can book production.', '您的待办：3 月 20 日前确认数量，我们好排产。', '', '中性'),
        ('c66', 'Open points: the packaging design isn\'t settled — we\'ll cover it on the next call.', '未决：包装设计还没定——下次通话再谈。', '', '中性'),
        ('c67', 'Please check the minutes and reply "confirmed" if they match your understanding.', '请核对纪要，如与您理解一致请回 "confirmed"。', '', '中性'),
        ('c68', 'If anything is missing, just add a comment in the shared document.', '如有遗漏，直接在共享文档里批注。', 'tag--friendly', '友好'),
        ('c69', 'I\'ve noted it as your action — no separate email needed.', '我把这条记成您的待办——不用另发邮件。', '', '中性'),
        ('c70', 'Let me summarise the actions before I write the minutes.', '写纪要前，我先把待办汇总一下。', '', '中性'),
        ('c71', 'That one needs Mr. Weber\'s decision, so I\'ve marked it "to be confirmed".', '这条要 Weber 先生定，我标成「待确认」。', '', '中性'),
        ('c72', 'Could you confirm the spelling of the attendee names for the minutes?', '能确认一下参会人姓名的拼写吗？纪要要用。', '', '中性'),
        ('c73', 'An updated quotation will follow by Wednesday 18:00 CET.', '更新后的报价最晚周三 18 点（CET）发出。', '', '中性'),
        ('c74', 'I\'ll follow up on Friday if the sample hasn\'t arrived.', '周五样品若未到，我再跟进。', '', '中性'),
        ('c75', 'Next call: Tuesday 25 March, 10:00 CET, 20 minutes — samples and packaging.', '下次通话：3 月 25 日周二 10 点（CET），20 分钟，谈样品与包装。', '', '中性'),
    ]),
    ('trouble', '故障与难局', 'Trouble', [
        ('c76', 'The line is very bad — could we try again in five minutes?', '线路很差——我们五分钟后再试一次好吗？', '', '中性'),
        ('c77', 'I think we lost the connection. Let me call you back.', '好像断线了，我给您回电。', '', '中性'),
        ('c78', 'Apologies for the delay — I was stuck in another meeting. Shall we start?', '抱歉迟到，上个会拖住了。我们开始吧？', '', '中性'),
        ('c79', 'There\'s a lot of noise on your side. Could you move somewhere quieter?', '您那边噪音很大，能换个安静点的地方吗？', '', '中性'),
        ('c80', 'Much of your audio is broken. Could we switch to video or WeChat?', '您的声音断断续续，我们转视频或微信通话好吗？', '', '中性'),
        ('c81', 'Your video is frozen — we can still hear you, so let\'s continue on audio.', '您的画面卡住了——声音还能听到，我们继续用音频。', '', '中性'),
        ('c82', 'I understand this is frustrating. Let me check and come back with a clear answer.', '我理解这让人着急。我核实一下，给您一个明确答复。', 'tag--friendly', '友好'),
        ('c83', 'I hear your concern about the price — let\'s look at what\'s driving it.', '我听到您对价格的顾虑——我们看看差价出在哪。', '', '中性'),
        ('c84', 'I don\'t want to keep you — let me send the details and we can talk tomorrow.', '不占用您时间了——我把细节发您，明天再谈。', 'tag--friendly', '友好'),
        ('c85', 'If we can\'t agree on the price today, I\'d rather not rush — can I come back within 24 hours?', '如果今天价格定不下，我不想草率——24 小时内回复您可以吗？', '', '中性'),
        ('c86', 'I have to leave for another call at 11:00 — can we continue tomorrow afternoon?', '我 11 点还有个会必须先走——明天下午继续可以吗？', '', '中性'),
        ('c87', 'We got cut off — I\'m resending the three points we didn\'t finish.', '刚才断了——我把没说完的三点重发一遍。', '', '中性'),
        ('c88', 'Thanks for your patience — the connection here is weak.', '谢谢耐心——这边信号不好。', 'tag--friendly', '友好'),
        ('c89', 'If this isn\'t a good time, I can call again tomorrow morning your time.', '现在不方便的话，我明天早上（您那边时间）再打。', 'tag--friendly', '友好'),
        ('c90', 'Let\'s take the numbers offline — I\'ll send them in writing so nothing gets lost.', '数字我们线下确认——我写成书面，免得漏。', '', '中性'),
    ]),
]

CHIPS = [
    ('all', '全部'),
    ('opening', '开场与转接'),
    ('clarity', '听辨确认'),
    ('schedule', '预约改期'),
    ('meeting', '视频会议'),
    ('minutes', '纪要与待办'),
    ('trouble', '故障难局'),
]

HEAD = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>电话会议句式库 · 外贸英语学习站</title>
<meta name="description" content="90 条电话与视频会议短句，按开场转接、听辨确认、预约改期、视频会议、纪要与待办、故障难局分类，附中英对照与语气标注。" />
<link rel="canonical" href="https://www.english.power-knowledge.tech/calls/phrases" />
<meta name="theme-color" content="#0a0a0a" />
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'><rect width='32' height='32' rx='7' fill='%230f766e'/><path d='M9 13v10M23 13v10M9 18h14' stroke='%23fff' stroke-width='2.4' stroke-linecap='round'/></svg>" />
<script>
  (function () {
    var IDS = ['dark-teal', 'blue', 'navy-tech', 'graphite', 'warm-paper', 'forest', 'indigo', 'sea-salt'];
    var BG = { 'dark-teal': '#0a0a0a', blue: '#f6f7f9', 'navy-tech': '#0b1a2b', graphite: '#f2f3f5', 'warm-paper': '#faf6ed', forest: '#0c1712', indigo: '#f6f5fc', 'sea-salt': '#eef7f7' };
    try {
      var q = new URLSearchParams(location.search).get('theme');
      var v = IDS.indexOf(q) >= 0 ? q : localStorage.getItem('pk-theme');
      if (IDS.indexOf(v) >= 0) {
        document.documentElement.dataset.theme = v;
        var m = document.querySelector('meta[name="theme-color"]');
        if (m && BG[v]) m.setAttribute('content', BG[v]);
      }
    } catch (e) {}
  })();
</script>
<link rel="stylesheet" href="/assets/css/theme-vars.css" />
<link rel="stylesheet" href="/assets/css/theme-switcher.css" />
<link rel="stylesheet" href="/assets/css/header.css" />
<link rel="stylesheet" href="/assets/css/footer.css" />
<link rel="stylesheet" href="/assets/css/site.css" />
</head>
<body>
<a class="skip-link" href="#main">跳到正文</a>

<header class="topbar">
  <div class="bar">
    <a class="brand" href="/" aria-label="外贸英语学习站首页">
      <i class="mark" aria-hidden="true"></i>
      <span class="brand-text">
        <span class="brand-en">TRADE ENGLISH</span>
        <span class="brand-sub">外贸英语 · 电话会议</span>
      </span>
    </a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="navlinks">目录 ▾</button>
    <nav class="navlinks" id="navlinks" aria-label="主导航">
      <a href="/">首页</a>
      <a href="/calls/" data-topic="calls">电话会议</a>
      <a href="/calls/templates">模板库</a>
      <a href="/calls/phrases">句式库</a>
      <a href="/email/">邮件英语</a>
      <a href="/expo/">展会英语</a>
      <a href="/glossary/">行业词汇</a>
      <a href="/calls/checklist">检查清单</a>
      <a href="/calls/quiz">自测</a>
    </nav>
    <a class="group-entry" href="https://power-knowledge.tech/">
      <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor"
           stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
        <path d="M15 21v-8a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v8"></path>
        <path d="M3 10a2 2 0 0 1 .709-1.528l7-5.999a2 2 0 0 1 2.582 0l7 5.999A2 2 0 0 1 21 10v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path>
      </svg>
      站群入口
    </a>
    <div id="pk-theme-switcher"></div>
  </div>
</header>

<main id="main">
  <section class="hero" style="padding:52px 0 24px">
    <div class="shell">
      <p class="eyebrow">电话会议句式库 · 90 条</p>
      <h1 style="font-size:clamp(24px,2.8vw,32px)">90 条电话与会议短句，按「这一步要干什么」分类</h1>
      <p class="lead">
        按一通电话到一场会的动线分：开场 → 听辨 → 预约 → 开会 → 纪要 → 故障。
        每条都标了语气档位：
        <span class="tag tag--formal">偏正式</span>
        <span class="tag">中性</span>
        <span class="tag tag--friendly">友好</span>
        点 ★ 收藏，下次打电话前把要用的十几条过两遍。
      </p>
    </div>
  </section>

  <div class="shell" style="padding-bottom:64px">
    <input class="search-input" id="phrase-search" type="search" placeholder="搜索英文或中文，例如：hold、重复、时区、纪要…" autocomplete="off" />
    <div class="filters">
'''

FOOT = '''    </div>

    <p class="empty-state" id="phrase-empty" hidden>没有匹配的句式，换个关键词或分类试试。</p>

    <div class="callout callout--tip">
      <span class="co-title">怎么用这 90 条</span>
      不要背全部。给自己选 <strong>3 句开场</strong>、<strong>4 句确认</strong>、
      <strong>3 句约时间</strong>、<strong>3 句会议控场</strong>、<strong>3 句收尾</strong>，一共 16 句，
      写在便签贴屏幕边，打够十次就是自己的了。要整份脚本和邮件时去 <a href="/calls/templates">模板库</a> 取现成的。
    </div>

    <div class="pager">
      <a href="/calls/templates"><small>上一页</small><strong>← 电话会议模板库</strong></a>
      <a class="next" href="/calls/checklist"><small>下一页</small><strong>检查清单 12 项 →</strong></a>
    </div>
  </div>
</main>

<footer>
  <div class="foot-wrap">
    <div class="foot-grid">
      <div class="foot-col">
        <div class="foot-brand">
          <i class="mark" aria-hidden="true"></i>
          <b>TRADE ENGLISH</b>
        </div>
        <p class="foot-desc">
          外贸英语学习站。主题一《邮件英语》管写，主题二《展会与客户拜访》管面对面，主题三《电话与视频会议》管隔着线路的实时沟通：把开场、听辨确认、时区预约、会议控场、纪要与故障应对拆成能直接用的话术、模板和清单。
        </p>
        <p class="foot-note foot-note-tight">
          视觉规范：power-knowledge.tech 站群通用 8 套主题，与主入口 / LLC 系列一致。
        </p>
        <a class="foot-back" href="https://power-knowledge.tech/">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor"
               stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <path d="M3 10.5 12 3l9 7.5"></path>
            <path d="M5 9.5V21h14V9.5"></path>
          </svg>
          返回站群入口
        </a>
      </div>
      <div class="foot-col">
        <h4>章节导航</h4>
        <div class="foot-links">
          <a href="/">首页</a>
          <a href="/calls/">电话与视频会议</a>
          <a href="/calls/framework">通话框架</a>
          <a href="/calls/clarity">听辨确认</a>
          <a href="/calls/scheduling">预约与提醒</a>
          <a href="/calls/meeting">视频会议</a>
          <a href="/calls/minutes">纪要与待办</a>
          <a href="/calls/trouble">故障与难局</a>
          <a href="/calls/templates">模板库</a>
          <a href="/calls/phrases">句式库</a>
          <a href="/calls/checklist">检查清单</a>
          <a href="/calls/quiz">自测</a>
          <a href="/email/">邮件英语</a>
          <a href="/expo/">展会英语</a>
          <a href="/glossary/">行业词汇</a>
          <a href="/calls/#faq">常见问题</a>
        </div>
      </div>
      <div class="foot-col">
        <h4>资料口径</h4>
        <p class="foot-note">
          内容基础：电话与会议口语参考《商务英语口语王》《商务英语实战精选》《Talk English》；商务书面与会议礼节参考《Guide to Good Business Communications》。例句中的公司、人名、号码、价格与单号均为虚构，仅作写法演示。
        </p>
        <p class="foot-note">
          时区与夏令时以欧盟、美国现行规则为例（CET/CEST、ET/PT），实际切换日期以当地公告为准；会议平台（Zoom / Teams 等）界面用语以各平台说明为准。
        </p>
        <h4 class="foot-h-gap">版权</h4>
        <p class="foot-note">
          站内例句、模板与讲解文字为作者整理撰写；提及的商标、标准与产品名称归各自权利人所有，仅作说明用途。
        </p>
      </div>
    </div>
    <div class="foot-legal">
      <div>
        <p class="foot-copy">© 2026 外贸英语学习站 · 内容仅供学习与写作参考</p>
        <div class="foot-beian">
          <a href="https://beian.miit.gov.cn/" target="_blank" rel="noopener noreferrer">苏ICP备2026073104号-1</a>
          <a href="https://beian.mps.gov.cn/#/query/webSearch?code=32021402005238"
             target="_blank" rel="noreferrer">
            <img src="/beian.png" alt="" />苏公网安备32021402005238号
          </a>
        </div>
      </div>
      <div class="foot-legal-right"><span class="app-version">v1.3.0</span></div>
    </div>
    <div class="foot-disclaimer">
      <p>
        <b>免责声明：</b>本站为个人非商业性语言学习分享，与任何企业、机构或客户无隶属关系，不代表雇主或第三方立场。
      </p>
      <p>
        站内句式、模板与讲解基于公开资料与个人实务整理，仅供学习与写作参考，不构成商业、法律或合规承诺；
        因直接套用站内表述导致的商务损失或纠纷，作者不承担责任。
      </p>
      <p>
        站内文字与整理成果著作权归作者所有，转载请注明出处且不得用于商业用途；
        文中提及的公司名、产品名、标准与商标归各自权利人，仅作技术说明，不代表隶属或背书。如涉第三方权利，请联系删除。
      </p>
    </div>
  </div>
</footer>

<script src="/assets/js/theme.js" defer></script>
<script src="/assets/js/site.js" defer></script>
</body>
</html>
'''


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def build():
    ids = []
    for prefix, cn, en, rows in GROUPS:
        for row in rows:
            ids.append(row[0])
    assert len(ids) == 90, len(ids)
    assert len(set(ids)) == 90, 'duplicate phrase id'

    parts = [HEAD]
    for key, label in CHIPS:
        cls = 'chip on' if key == 'all' else 'chip'
        parts.append('      <button class="%s" type="button" data-cat="%s">%s</button>\n' % (cls, key, label))
    parts.append('      <button class="chip" type="button" id="only-fav" aria-pressed="false">只看收藏 ★</button>\n')
    parts.append('      <span class="hint" id="phrase-count" style="align-self:center;font-size:12.5px;color:var(--color-text-muted)"></span>\n')
    parts.append('    </div>\n\n    <div id="phrase-list">\n')

    for key, cn, en, rows in GROUPS:
        parts.append('\n      <div class="phrase-group" data-cat="%s">\n' % key)
        parts.append('        <h3>%s · %s</h3>\n' % (cn, en))
        for pid, e, c, tcls, tlabel in rows:
            parts.append('        <div class="phrase" data-id="%s">\n' % pid)
            parts.append('          <div><div class="ph-en">%s</div><div class="ph-cn">%s</div></div>\n' % (esc(e), esc(c)))
            tagcls = ('tag ' + tcls) if tcls else 'tag'
            parts.append('          <div class="ph-side"><span class="%s">%s</span><button class="icon-btn fav-btn" type="button" aria-pressed="false" title="收藏这句">★</button></div>\n' % (tagcls, tlabel))
            parts.append('        </div>\n')
        parts.append('      </div>\n')

    parts.append(FOOT)

    html = ''.join(parts)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with io.open(OUT, 'w', encoding='utf-8', newline='\n') as f:
        f.write(html)
    print('wrote', OUT, len(html), 'chars;', sum(len(g[3]) for g in GROUPS), 'phrases in', len(GROUPS), 'groups')
    for key, cn, en, rows in GROUPS:
        print('  %-10s %2d  %s' % (key, len(rows), cn))


if __name__ == '__main__':
    build()
