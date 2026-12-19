#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Topic 02 句式库生成脚本：staging -> expo/phrases.html

为什么不手写 80 个短语块：数量与分组（12/14/12/14/16/12 = 80）是验收硬指标，
写成数据再渲染可以保证分类闭合、组内计数与 id 唯一；生成结果直接提交静态文件。

运行：python tools/build_expo_phrases.py
"""
import io
import os
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'expo', 'phrases.html')

# (id 前缀, data-cat, 中文标题, 英文副标题, [(id, en, cn, tag_class, tag_label)])
GROUPS = [
    ('invite', '邀请与预约', 'Invite & Book', [
        ('inv1', 'Will you be at Canton Fair next month? We\'ll be at Booth 12.2 C18.', '你下个月来广交会吗？我们在 12.2 C18 展位。', '', '中性'),
        ('inv2', 'Would Tuesday 10:00 or Wednesday 14:00 work for a 20-minute look?', '周二 10 点或周三 14 点，哪个方便？看 20 分钟。', '', '中性'),
        ('inv3', 'We\'ll be showing two new panels and a live flicker-free demo.', '我们会展两款新面板，还有无频闪现场演示。', '', '中性'),
        ('inv4', 'Stop by our booth — Hall 12.2, C18. I\'ll keep a sample ready for you.', '路过我们展位看看——12.2 馆 C18，我给您留个样品。', 'tag--friendly', '友好'),
        ('inv5', 'If the dates don\'t work, I can send two samples and the test report to your office.', '如果时间来不了，我可以寄两只样品和测试报告到您办公室。', '', '中性'),
        ('inv6', 'No problem at all. Would Thursday 11:00 work instead? I\'ll hold the sample for you.', '完全没问题。改到周四 11 点可以吗？样品我先给您留着。', 'tag--friendly', '友好'),
        ('inv7', 'I\'ll have the 36W sample and your test report ready at the booth.', '我会在展位备好 36W 样品和您的测试报告。', '', '中性'),
        ('inv8', 'A quick reminder — we\'re at Booth 12.2 C18, and our meeting is set for Tuesday 10:00.', '提醒一下：我们在 12.2 C18，约的是周二 10 点。', '', '中性'),
        ('inv9', 'If your plans change, just reply and we\'ll find another slot.', '计划有变直接回复，我们再换个时间。', 'tag--friendly', '友好'),
        ('inv10', 'Would you like me to send the invitation to your colleague as well?', '需要我也把邀请发给您的同事吗？', '', '中性'),
        ('inv11', 'Shall I book 20 minutes in your calendar, or would a shorter stop be better?', '我在您日历上约 20 分钟，还是短停一下更合适？', '', '中性'),
        ('inv12', 'I\'ll confirm the booth number and send you a map the week before the show.', '展前一周我会确认展位号并发您路线图。', '', '中性'),
    ]),
    ('opening', '展位开场', 'Opening', [
        ('open1', 'Hi, are you sourcing panel lights for projects or for resale?', '您好，您这次看面板灯是项目用还是转售？', '', '中性'),
        ('open2', 'Hi there — we make commercial LED panel lights. What are you looking for at the show?', '您好，我们做商业 LED 面板灯。这次展会您主要找什么？', '', '中性'),
        ('open3', 'We make commercial LED panel lights — mostly for projects in Europe. What\'s the main spec you\'re looking for?', '我们做商业 LED 面板灯，主要供欧洲项目。您主要找什么规格？', '', '中性'),
        ('open4', 'Which market are you buying for?', '您采购是供哪个市场？', '', '中性'),
        ('open5', 'What\'s the application — office, retail, or warehouse?', '用在什么场景——办公室、零售还是仓库？', '', '中性'),
        ('open6', 'What matters most: price, certification, or lead time?', '您最看重哪一点：价格、认证还是交期？', '', '中性'),
        ('open7', 'Are you looking for stock items or something made to your spec?', '您找现货还是按规格定做？', '', '中性'),
        ('open8', 'First time at the show, or are you a regular visitor?', '第一次来展会，还是常客？', 'tag--friendly', '友好'),
        ('open9', 'Would you like a quick 30-second run-through of the range?', '要不要我用 30 秒给您过一遍产品线？', '', '中性'),
        ('open10', 'Here\'s our card — I\'m Lin Tao, export sales. And you are...?', '这是我的名片，我是外贸销售林涛。您是……？', 'tag--friendly', '友好'),
        ('open11', 'We supply 12 lighting distributors in Europe. Are you in a similar line?', '我们在欧洲供 12 家照明经销商。您也是做这行的吗？', '', '中性'),
        ('open12', 'Take your time — I\'ll leave the spec sheet here. I\'m at the booth if you have a question.', '您慢慢看，规格书放这儿。有问题我在展位。', '', '中性'),
        ('open13', 'What are you sourcing at the show this year?', '您今年来展会主要找什么？', '', '中性'),
        ('open14', 'May I send the spec sheet and price list to your email? What\'s the best address?', '我能把规格书和价目表发到您邮箱吗？哪个地址最方便？', '', '中性'),
    ]),
    ('discovery', '需求提问', 'Discovery', [
        ('disc1', 'Are you the buyer for the project, or is there a team that approves suppliers?', '项目采购是您定，还是有团队审批供应商？', 'tag--formal', '偏正式'),
        ('disc2', 'Who else is involved in approving the supplier?', '还有谁参与供应商审批？', '', '中性'),
        ('disc3', 'What\'s your target price for this specification?', '这个规格您的目标价是多少？', '', '中性'),
        ('disc4', 'What quantity are you planning for the first order?', '首单计划订多少？', '', '中性'),
        ('disc5', 'Are you buying for one project or for stock?', '您是为单个项目采购，还是备库存？', '', '中性'),
        ('disc6', 'Which certifications do you need for your market?', '您的市场需要哪些认证？', '', '中性'),
        ('disc7', 'What\'s your current lead time from your present supplier?', '目前供应商给您的交期是多久？', '', '中性'),
        ('disc8', 'What\'s not working with your current supplier?', '目前供应商哪里让您不满意？', '', '中性'),
        ('disc9', 'Do you need OEM packaging, or is neutral packing fine?', '您要 OEM 包装，还是中性包装就可以？', '', '中性'),
        ('disc10', 'What\'s your target date for the first shipment?', '首批发货您希望什么时候？', '', '中性'),
        ('disc11', 'Is the 36W version or the 24W version closer to what you need?', '您更需要 36W 还是 24W 版本？', '', '中性'),
        ('disc12', 'So that\'s 1,000 pieces for the first order, not per quarter — correct?', '也就是首单 1,000 只，不是每季度 1,000 只——对吗？', '', '中性'),
    ]),
    ('quote', '现场报价', 'On-site Quote', [
        ('quote1', 'For 500 pcs, USD 12.40 per piece, FOB Ningbo.', '500 只单价 12.40 美元，宁波离岸价。', '', '中性'),
        ('quote2', 'If you can commit to 1,000 pcs per shipment, we can get to USD 11.90.', '如果每批能定 1,000 只，可以做到 11.90 美元。', '', '中性'),
        ('quote3', 'Our MOQ is 300 pcs per model; mixed models in one container are fine.', '起订量每个型号 300 只，同柜混装可以。', '', '中性'),
        ('quote4', 'That price includes export packing but excludes freight and insurance.', '这个价含出口包装，不含运费和保险。', 'tag--formal', '偏正式'),
        ('quote5', 'Lead time is 25 days after deposit — confirm by 20 March and we can catch the 8 April vessel.', '交期是定金后 25 天——3 月 20 日前确认能赶上 4 月 8 日船期。', '', '中性'),
        ('quote6', 'May I ask what\'s driving the target — the chip, the driver, or the structure?', '能问一下目标价的依据吗——芯片、驱动还是结构？', '', '中性'),
        ('quote7', 'We can offer a 100 lm/W version with a 3-year warranty at USD 10.80.', '我们可以给 100 lm/W、三年质保的版本，10.80 美元。', '', '中性'),
        ('quote8', 'I don\'t want to give you a number I can\'t hold. Let me confirm with the factory and email you before noon tomorrow.', '我不想给一个守不住的数。我跟工厂确认，明天中午前邮件回您。', '', '中性'),
        ('quote9', 'Samples are free of charge; please cover the courier, and we can deduct it from your first order.', '样品免费，快递费请承担，首单可抵扣。', '', '中性'),
        ('quote10', 'This quotation is valid until 25 March, subject to the specification we discussed.', '本报价有效期到 3 月 25 日，以我们谈的规格为准。', 'tag--formal', '偏正式'),
        ('quote11', 'If you can pay 30% deposit, we can hold this price for two more weeks.', '如果能付 30% 定金，这个价我们可以再保留两周。', '', '中性'),
        ('quote12', 'The price difference is in the driver — the one with the flicker-free driver is USD 0.60 more.', '差价在驱动——无频闪驱动那款贵 0.60 美元。', '', '中性'),
        ('quote13', 'Let me write that down: 500 pcs at USD 12.40, FOB Ningbo, lead time 25 days. Is that correct?', '我记一下：500 只、12.40 美元、FOB 宁波、交期 25 天，对吗？', '', '中性'),
        ('quote14', 'I can\'t promise the 4 April date at this booth, but I can confirm it by email tomorrow morning.', '在展位上我没法保证 4 月 4 日，但明早邮件可以确认。', '', '中性'),
    ]),
    ('visit', '看厂接待', 'Factory Visit', [
        ('visit1', 'Here is the plan for your visit on 18 March: 9:30 pickup at the hotel, 10:00 brief, 10:20 production line and lab.', '这是 3 月 18 日的安排：9:30 酒店接，10:00 简报，10:20 产线和实验室。', '', '中性'),
        ('visit2', 'Thank you for making the time today. We have about two hours.', '感谢您今天抽时间过来，我们大约有两个小时。', 'tag--friendly', '友好'),
        ('visit3', 'First a short overview, then the line, then your questions.', '先简短介绍，再看产线，最后回答问题。', '', '中性'),
        ('visit4', 'For safety, please keep behind the yellow line and no photos in the SMT area.', '为了安全，请站在黄线外，SMT 区域不要拍照。', '', '中性'),
        ('visit5', 'I can send you our official line photos later.', '稍后我可以把公司的产线照片发您。', '', '中性'),
        ('visit6', 'This line produces 30,000 panels a month.', '这条线每月生产 3 万只面板灯。', '', '中性'),
        ('visit7', 'Here is our 500-hour aging test — every batch is sampled here.', '这是我们的 500 小时老化测试，每批都在这里抽检。', '', '中性'),
        ('visit8', 'Good question — let me check that with our engineer and confirm it in writing today.', '好问题——我跟工程师确认，今天书面回复您。', '', '中性'),
        ('visit9', 'This is our QC station; each panel is checked for lumen output and color consistency.', '这是我们的质检工位，每只面板都测光通量和色一致性。', '', '中性'),
        ('visit10', 'Before you leave, I\'d like to confirm two points: the 36W spec and the sample address.', '您走之前我想确认两点：36W 规格和样品地址。', '', '中性'),
        ('visit11', 'I\'ll send the meeting notes and quotation by tomorrow.', '我明天会把会议纪要和报价发您。', '', '中性'),
        ('visit12', 'Any dietary restrictions? We\'re booking lunch for tomorrow.', '饮食上有什么忌口吗？我们订明天的午餐。', '', '中性'),
        ('visit13', 'Would you like to try a local beer, or would you prefer tea?', '想尝尝本地啤酒，还是喝茶？', 'tag--friendly', '友好'),
        ('visit14', 'Would you prefer this seat? It\'s closer to the screen.', '您坐这个位子吧？离屏幕近一些。', 'tag--friendly', '友好'),
        ('visit15', 'Please let me know which hotel you\'re staying at so I can arrange the pickup.', '请告诉我您住哪家酒店，我安排接送。', '', '中性'),
        ('visit16', 'It was a pleasure having you here. I\'ll follow up with the notes today.', '很高兴您能来。我今天把纪要发您。', 'tag--friendly', '友好'),
    ]),
    ('followup', '展后跟进', 'Follow-up', [
        ('fu1', 'Good to meet you at Booth 12.2 C18.', '很高兴在 12.2 C18 展位见到您。', '', '中性'),
        ('fu2', 'You asked about the 36W panel with a 5-year warranty.', '您问的是 36W、五年质保的面板灯。', '', '中性'),
        ('fu3', 'Attached: the spec sheet and quotation, valid to 25 March.', '附件是规格书和报价，有效期到 3 月 25 日。', '', '中性'),
        ('fu4', 'Shall I send two samples to your Guangzhou office this week?', '这周我寄两只样品到您广州办公室好吗？', '', '中性'),
        ('fu5', 'Would it help if I send a driver sample to your office? I\'ll need the address and a phone number for the courier.', '要不要我寄个驱动样品到您办公室？需要地址和快递联系电话。', 'tag--friendly', '友好'),
        ('fu6', 'I\'ll follow up next Tuesday with the test report from your sample. If anything changes in between, just reply here.', '下周二我带样品测试报告跟进。期间有变化直接回复这封邮件。', '', '中性'),
        ('fu7', 'No rush — I\'ll check back in late June before your next project.', '不着急——六月底您下个项目前我再联系您。', 'tag--friendly', '友好'),
        ('fu8', 'Sorry we missed you at the fair. Here\'s our new range — if useful, send me your address and I\'ll post a sample.', '很遗憾展会没见到您。这是我们新品——有用的话发我地址，我寄个样品。', 'tag--friendly', '友好'),
        ('fu9', 'Understood. If your current supplier\'s lead time slips, keep us in mind — we keep stock of this model.', '理解。如果现在供应商交期出问题，记得我们——这款我们备有库存。', '', '中性'),
        ('fu10', 'Quick update: we\'ve added a 600×600 version to the 36W range — would that fit the project?', '快速同步：36W 系列新增了 600×600 版本——适合您的项目吗？', '', '中性'),
        ('fu11', 'Just checking whether the samples arrived and how they tested on your bench.', '想确认样品是否收到，在您那边测试结果如何。', '', '中性'),
        ('fu12', 'If the timing isn\'t right, tell me when to check back — I\'ll put a note in my calendar.', '如果时机不合适，告诉我什么时候再联系——我记在日历上。', 'tag--friendly', '友好'),
    ]),
]

CHIPS = [
    ('all', '全部'),
    ('invite', '邀约预约'),
    ('opening', '展位开场'),
    ('discovery', '需求提问'),
    ('quote', '现场报价'),
    ('visit', '看厂接待'),
    ('followup', '展后跟进'),
]

HEAD = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>展会句式库 · 外贸英语学习站</title>
<meta name="description" content="80 条展会与客户拜访现场短句，按邀约预约、展位开场、需求提问、现场报价、看厂接待、展后跟进分类，附中英对照与语气标注。" />
<link rel="canonical" href="https://www.english.power-knowledge.tech/expo/phrases" />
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
        <span class="brand-sub">外贸英语 · 展会拜访</span>
      </span>
    </a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="navlinks">目录 ▾</button>
    <nav class="navlinks" id="navlinks" aria-label="主导航">
      <a href="/">首页</a>
      <a href="/expo/" data-topic="expo">展会英语</a>
      <a href="/expo/templates">模板库</a>
      <a href="/expo/phrases">句式库</a>
      <a href="/email/">邮件英语</a>
      <a href="/glossary/">行业词汇</a>
      <a href="/expo/checklist">检查清单</a>
      <a href="/expo/quiz">自测</a>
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
      <p class="eyebrow">展会句式库 · 80 条</p>
      <h1 style="font-size:clamp(24px,2.8vw,32px)">80 条现场短句，按「这一步要干什么」分类</h1>
      <p class="lead">
        按现场动线分，不按语法分：邀约 → 开场 → 提问 → 报价 → 看厂 → 跟进。
        每条都标了语气档位：
        <span class="tag tag--formal">偏正式</span>
        <span class="tag">中性</span>
        <span class="tag tag--friendly">友好</span>
        点 ★ 收藏，出发前把要用的十几条过两遍。
      </p>
    </div>
  </section>

  <div class="shell" style="padding-bottom:64px">
    <input class="search-input" id="phrase-search" type="search" placeholder="搜索英文或中文，例如：booth、报价、样品…" autocomplete="off" />
    <div class="filters">
'''

FOOT = '''    </div>

    <p class="empty-state" id="phrase-empty" hidden>没有匹配的句式，换个关键词或分类试试。</p>

    <div class="callout callout--tip">
      <span class="co-title">怎么用这 80 条</span>
      不要背全部。出发前按自己的展位选 <strong>3 句开场</strong>、<strong>4 个提问</strong>、
      <strong>3 句报价</strong>、<strong>2 句收尾</strong>，一共 12 句，写到一张卡片上，现场能脱口而出就够了。
      需要整封邮件时去 <a href="/expo/templates">模板库</a> 取现成的。
    </div>

    <div class="pager">
      <a href="/expo/templates"><small>上一页</small><strong>← 展会模板库</strong></a>
      <a class="next" href="/expo/checklist"><small>下一页</small><strong>检查清单 15 项 →</strong></a>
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
          外贸英语学习站。主题一《邮件英语》管写，主题二《展会与客户拜访》管面对面：把展前邀约、展位开场、现场报价、看厂接待、送样跟进与礼仪拆成能直接用的短句、模板和清单。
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
          <a href="/expo/">展会与客户拜访</a>
          <a href="/expo/prep">展前邀约</a>
          <a href="/expo/booth">展位与报价</a>
          <a href="/expo/visit">看厂与跟进</a>
          <a href="/expo/etiquette">礼仪与禁忌</a>
          <a href="/expo/templates">模板库</a>
          <a href="/expo/phrases">句式库</a>
          <a href="/expo/checklist">检查清单</a>
          <a href="/expo/quiz">自测</a>
          <a href="/email/">邮件英语</a>
          <a href="/glossary/">行业词汇</a>
          <a href="/expo/#faq">常见问题</a>
        </div>
      </div>
      <div class="foot-col">
        <h4>资料口径</h4>
        <p class="foot-note">
          内容基础：口语短句与展会话术参考《商务英语口语王》《商务英语实战精选》；礼仪与区域行为参考《跨文化商务交际英语》。例句中的公司、人名、价格、展位与单号均为虚构，仅作写法演示。
        </p>
        <p class="foot-note">
          各地礼仪差异较大，文中速查表只列常见商务场合的通用做法；具体以对方文化、企业与个人习惯为准。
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
      <div class="foot-legal-right"><span class="app-version">v1.2.0</span></div>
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
    assert len(ids) == 80, len(ids)
    assert len(set(ids)) == 80, 'duplicate phrase id'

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
            parts.append('        <div class="phrase" data-id="x-%s">\n' % pid)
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
