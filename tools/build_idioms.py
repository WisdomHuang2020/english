# -*- coding: utf-8 -*-
"""配套资料 · 习语卡片（/idioms/）：60 张商务习语卡片（6 类，每类 9–11 张）。
素材：Lingo Mastery《The Business English Vocabulary Builder》的习语词条，
释义、例句与用法提示按外贸场景自写（不逐字转载原书）。
运行：python tools/build_idioms.py
"""
import io
import json
import os

import topiclib as T

SLUG = 'idioms/index'
PAGE_PATH = '/idioms/'
SITE = 'https://www.english.power-knowledge.tech'

# (cat_key, 中文类名, 英文小标题, [(term, cn, def, ex, ex_cn, note), ...])
CATS = [
    ('deal', '谈判与议价', 'price, terms, leverage', [
        ('ballpark figure', '大致数字；粗略报价',
         'A rough estimate, not an exact number.',
         'Could you give us a ballpark figure for 5,000 units, just so we know the budget range?',
         '5,000 台的量，能给个大概价吗？我们先摸一下预算范围。',
         '谈判初期试探用；正式报价仍用 quotation / formal offer，别把 ballpark figure 当承诺价。'),
        ('the bottom line', '底线；最终结果（也指净利润）',
         'The most important fact or limit — or, in accounting, net profit.',
         'The bottom line is we can accept 3% off, but not 5%.',
         '底线是：最多让 3%，5% 不行。',
         '说「说到底」用 The bottom line is (that)…；谈利润时写 net profit 更清楚，避免歧义。'),
        ('cut to the chase', '直奔主题，跳过铺垫',
         'To get straight to the point without wasting time.',
         'Let’s cut to the chase: is the 4,000-unit order confirmed or not?',
         '直接说吧：4,000 台的订单到底确认了没有？',
         '口语、偏直接，适合电话或熟客；正式邮件可换成 To get straight to the point。'),
        ('hold one’s ground', '守住立场，不让步',
         'To keep your position despite pressure to change it.',
         'We held our ground on the 30% deposit, and the buyer finally agreed.',
         '30% 定金我们没松口，客户最后还是同意了。',
         '过去式 held one’s ground；谈判里比 refuse to move 自然，反义 give way。'),
        ('give-and-take', '互让；有来有往',
         'A fair exchange in which both sides accept some compromise.',
         'A good supply agreement needs some give-and-take on both sides.',
         '一份好的供货协议需要双方各让一步。',
         '可作名词也可作形容词；说「各让一步」还能用 meet someone halfway。'),
        ('a win-win situation', '双赢局面',
         'An outcome that benefits both sides.',
         'Cutting the lead time to 20 days is a win-win situation: you get stock sooner, and we get steady orders.',
         '交期缩到 20 天是双赢：你们早点拿到货，我们能稳定接单。',
         '有点用滥（cliché），一封邮件用一次足够；后面补上双方各自的好处才有说服力。'),
        ('the upper hand', '占上风；掌握主动',
         'An advantage over the other side in a negotiation or competition.',
         'Once they knew we had a second supplier, we had the upper hand.',
         '他们一知道我们还有第二家供应商，主动权就到我们手里了。',
         '常用 gain / have / get the upper hand；反义 lose the upper hand。'),
        ('play hardball', '来硬的；强硬施压',
         'To negotiate in a tough, uncompromising way.',
         'If they keep playing hardball on price, we’ll hold back the samples.',
         '他们在价格上再来硬的，我们就先扣着样品。',
         '偏口语，带一点负面色彩；还要长期合作时慎用，可以换成 we need to stand firm。'),
        ('sweeten the deal', '加点甜头；让条件更有吸引力',
         'To make an offer more attractive by adding something extra.',
         'We can sweeten the deal by covering half the tooling cost if you commit to 10,000 units.',
         '你们要是能定 10,000 台，我们可以承担一半开模费，让条件更诱人。',
         'sweeten the deal；名词 sweetener 指「额外给的好处」。让步时别一上来把甜头全给完。'),
        ('a deal breaker', '一票否决的条件；谈不拢就免谈',
         'A condition that makes an agreement impossible if the other side does not accept it.',
         'Exclusive rights for five years would be a deal breaker for us.',
         '五年独家权对我们来说是免谈条件。',
         'a deal breaker / deal-breaker；反义 a deal maker。说清哪条是底线，比反复说 cannot accept 更省时间。'),
        ('lowball', '故意报低价',
         'To offer a price that is much lower than what is fair or realistic.',
         'The buyer lowballed us at USD 3.50, well below our material cost.',
         '客户一口压到 3.50 美元，已经低于我们的材料成本了。',
         '动词 lowball，名词/形容词 lowball offer。遇到低球先问清数量、规格与认证范围，别急着跟着降。'),
    ]),
    ('time', '进度与时间', 'deadlines, schedules, timing', [
        ('get the ball rolling', '启动；带个头把事做起来',
         'To start a process or activity.',
         'We’ll get the ball rolling by sending the samples this week.',
         '我们这周先把样品寄出去，把流程带起来。',
         '中性偏口语，适合内部沟通和轻松邮件；正式邮件可用 start the process。'),
        ('ahead of the curve', '领先一步；走在前面',
         'More advanced or better prepared than others.',
         'Our new driver design is ahead of the curve — competitors are still using last year’s platform.',
         '我们的新驱动设计已经领先一步，对手还在用去年的平台。',
         '常搭配 be ahead of the curve；形容人也可说 stay ahead of the trend。'),
        ('back to square one', '回到原点；推倒重来',
         'Back to the starting point after a plan or attempt fails.',
         'The buyer rejected the packaging proof, so we’re back to square one.',
         '客户把包装稿否了，我们又得从头来。',
         '口语化；正式汇报可写 restart from the beginning。'),
        ('on the back burner', '暂时搁置；往后放',
         'Postponed or given low priority for now.',
         'The US launch is on the back burner until the certification comes through.',
         '美国市场上市先放一放，等认证下来再说。',
         '搭配 put something on the back burner；反义 bring it to the front burner。'),
        ('up in the air', '悬而未决',
         'Not yet decided; uncertain.',
         'The shipment date is still up in the air because the vessel has not been confirmed.',
         '船还没定，船期暂时悬着。',
         '常与 still、leave 连用：leave the quantity up in the air；比 not decided 更有画面。'),
        ('down to the wire', '拖到最后关头；最后一刻才定',
         'Until the very last possible moment.',
         'The contract went down to the wire, but both sides signed on Friday afternoon.',
         '合同拖到最后一刻，不过周五下午双方总算签了。',
         '说时间紧：go down to the wire；比 at the last minute 更强调「压线」。'),
        ('at the eleventh hour', '最后关头；临门一变',
         'At the last possible moment, especially just before a deadline.',
         'The buyer changed the payment terms at the eleventh hour.',
         '客户在最后关头改了付款条件。',
         '多指「临门一变」；语气偏正式，可放句首或句末。'),
        ('jump the gun', '过早行动；抢跑',
         'To act too early, before the right time.',
         'We jumped the gun by quoting before the buyer confirmed the specification.',
         '规格还没确认我们就报价，确实抢早了。',
         '常用于自我检讨；要等等再说可用 hold off / wait for confirmation。'),
        ('in the pipeline', '在筹备中；在推进中',
         'Being planned or in progress.',
         'We have two outdoor models in the pipeline for Q3.',
         '我们三季度有两款户外新品在推进。',
         'in the pipeline；多用于新品、项目、订单；后面接 for + 时间。'),
        ('against the clock', '抢时间；赶在截止前',
         'In a hurry to finish something before a deadline.',
         'We were racing against the clock to ship before the cut-off.',
         '我们当时抢时间赶在截关前出货。',
         '常搭配 race / work / be against the clock；比 hurry 更有画面，正式邮件也能用。'),
        ('buy time', '争取时间；拖一拖',
         'To delay something in order to get more time.',
         'Could we buy a week\'s time by asking for a revised sample?',
         '我们能不能以「补寄修改样」为由争取一周？',
         'buy time 或 buy ourselves some time；不是「买时间」的字面意思，后面常接 by doing sth。'),
    ]),
    ('risk', '风险与问题', 'mistakes, delays, trouble', [
        ('in hot water', '陷入麻烦；惹上麻烦',
         'In trouble or in a difficult situation.',
         'Our forwarder is in hot water with customs over the missing certificate.',
         '货代因为漏了一份证书，正在海关那边麻烦缠身。',
         'be in hot water with someone；比 have a problem 更口语，别用于正式索赔函。'),
        ('drop the ball', '掉链子；失职弄砸',
         'To make a mistake by failing to do something you were responsible for.',
         'We dropped the ball on the shipping marks and had to reprint 2,000 cartons.',
         '箱唛这事我们掉链子了，只好重印 2,000 箱。',
         '承认失误的常用说法；对外正式担责写 We take full responsibility。'),
        ('fall through the cracks', '被漏掉；没人管了',
         'To be overlooked or forgotten, usually in a busy process.',
         'The spare-parts order fell through the cracks when the sales rep changed.',
         '业务员一换，配件那张单就没人跟了。',
         '常用于交接、流程漏洞；改进措施可说 close the gap。'),
        ('go down the drain', '打水漂；全白费',
         'To be wasted or lost completely.',
         'The deposit would go down the drain if the buyer walked away.',
         '客户要是跑了，定金就打水漂了。',
         '口语；sth goes down the drain，注意别写成 go to drain。'),
        ('the last straw', '最后一根稻草；忍无可忍的那一下',
         'The final problem that makes a situation unbearable.',
         'The third delay was the last straw — we cancelled the order.',
         '第三次延误彻底触底，我们取消了订单。',
         '完整说法 the last straw that breaks the camel’s back；常作主语。'),
        ('cut corners', '偷工减料；走捷径省成本',
         'To do something cheaply or quickly by skipping necessary steps.',
         'We won’t cut corners on inspection just to hit the price target.',
         '为了压到目标价就省掉检验环节，这种事我们不做。',
         '贬义；承诺质量时写 no shortcuts 或 we inspect every batch 更直接。'),
        ('between a rock and a hard place', '进退两难；两头为难',
         'Facing two options that are both bad.',
         'With the deadline moved up, we’re between a rock and a hard place: air freight or miss the launch.',
         '交期一提前我们就两难了：走空运，还是赶不上上市。',
         '强调「两个选择都不好」；只是不好选但不严重时说 it’s a tough call 就够。'),
        ('nip it in the bud', '扼杀在萌芽；早处理',
         'To stop a problem early before it becomes serious.',
         'Let\'s nip the labelling issue in the bud before the first shipment.',
         '标签问题赶在首票出货前先解决掉，别拖大。',
         'nip sth in the bud；适合提出预防措施，比 solve it early 生动。'),
        ('take a hit', '受打击；吃点亏',
         'To suffer a loss or damage.',
         'We took a hit on the first order but won the account for the long run.',
         '第一单我们亏了点，但把这个客户长期拿下了。',
         'take a hit on + 方面；口语与半正式邮件都可用，正式财报用 incur a loss。'),
        ('smooth over', '缓和；把矛盾抹平',
         'To make a disagreement or problem seem less serious.',
         'A quick call helped smooth over the misunderstanding about the shipping marks.',
         '打了个电话，把箱唛那点误会缓和下来了。',
         'smooth over + 分歧/误会；它只是缓和、没解决根因，后面要接实际补救动作。'),
    ]),
    ('talk', '沟通与会议', 'updates, meetings, signals', [
        ('touch base', '简短联系一下；碰一下',
         'To make brief contact with someone, usually to share updates.',
         'I’ll touch base with the factory on Monday and confirm the quantity.',
         '我周一跟工厂碰一下，把数量定下来。',
         'touch base with someone；日常口语为多，正式邮件用 get in touch / follow up。'),
        ('in the loop', '知情；在沟通圈里',
         'Informed about what is happening.',
         'Please keep me in the loop on any change to the shipping schedule.',
         '船期有任何变化请随时同步我。',
         'keep someone in the loop，反义 out of the loop / in the dark；邮件高频。'),
        ('in a nutshell', '简而言之；一句话',
         'In a few words; briefly.',
         'In a nutshell, the price is fixed for 12 months, freight excluded.',
         '一句话：价格 12 个月不变，运费另算。',
         '口语总结用；正式纪要用 in summary / to sum up。'),
        ('read between the lines', '听出弦外之音；读懂话外之意',
         'To understand what someone really means without their saying it directly.',
         'Reading between the lines, I think the buyer is worried about the lead time, not the price.',
         '听意思，客户真正担心的是交期，不是价格。',
         '常放句首：Reading between the lines, …；可用于回信前的判断。'),
        ('on the same page', '达成一致；口径一致',
         'In agreement about what is happening or what will be done.',
         'Let’s make sure the factory and the sales team are on the same page before the call.',
         '开会前先确保工厂和业务口径一致。',
         'be / get on the same page (with someone)；开会前对齐常用。'),
        ('keep someone updated', '随时向某人通报进展',
         'To tell someone regularly about the latest developments.',
         'Could you keep us updated on the vessel schedule?',
         '船期有进展麻烦随时告诉我们。',
         'keep sb posted 同义更口语；后面接 on + 事项。'),
        ('get wind of', '听到风声；听说（消息或传闻）',
         'To hear about something, often before it becomes public.',
         'The buyer got wind of the price increase and asked to lock the current rate.',
         '客户听到涨价的风声，要求按现价锁价。',
         'get wind of sth；多指传闻或私下得知，不用于正式通知。'),
        ('circle back', '回头再谈；稍后再联系',
         'To return to a topic or contact someone again later.',
         'Let\'s circle back to the payment terms after you have checked with finance.',
         '你跟财务确认后，我们再回头谈付款条件。',
         '美式职场高频；正式邮件可写 revisit this point later。别写成 circle around。'),
        ('break the ice', '破冰；打开话题',
         'To make people feel more relaxed when they first meet.',
         'He broke the ice by asking about the flight before we started the meeting.',
         '开会前他先问了句航班顺不顺，把气氛打开了。',
         'break the ice；名词 icebreaker 指破冰话题。电话、展会、第一次视频会都用得上。'),
        ('take it offline', '私下再议；会后单独谈',
         'To discuss something privately or separately, not in the current meeting.',
         'Let\'s take the pricing details offline and keep this call on the schedule.',
         '价格细节我们私下再谈，这次电话先对进度。',
         'take sth offline；会议里把敏感或跑题的话题移出公开讨论。不是字面的「断网」。'),
    ]),
    ('money', '成本与收益', 'prices, costs, margins', [
        ('a cash cow', '摇钱树；稳定的现金来源',
         'A product or business that reliably generates a lot of profit.',
         'The 12-watt tube is our cash cow — it funds the new lighting line.',
         '12 瓦灯管是我们的摇钱树，新灯线就靠它养。',
         '商业口语，略带调侃；正式报告可写 core / flagship product。'),
        ('cost a pretty penny', '花大价钱；不便宜',
         'To be expensive.',
         'Expressing the samples cost a pretty penny, but it saved the launch date.',
         '寄样走快件花了些钱，但保住了上市日。',
         '口语；pretty penny 这里就是「一大笔钱」，别按字面理解成「便宜」。'),
        ('tighten one’s belt', '勒紧裤腰；紧缩开支',
         'To reduce spending in response to harder times.',
         'After two lost deals, the company began tightening its belt.',
         '丢了两张单之后，公司开始砍预算。',
         '动词 tighten one’s belt；名词写法 belt-tightening 也常见。'),
        ('foot the bill', '买单；承担费用',
         'To pay for something.',
         'The buyer agreed to foot the bill for the third-party inspection.',
         '客户同意承担第三方验货的费用。',
         '通常指一笔不小的费用；谈费用归属时很自然：Who foots the bill for…?'),
        ('in the black', '有盈利；没有赤字',
         'Making a profit rather than a loss.',
         'The new line is finally in the black after 18 months.',
         '新线做了 18 个月，终于见利了。',
         '反义 in the red（亏损）；转亏为盈可写 turn a loss into a profit。'),
        ('pay through the nose', '被宰；花冤枉钱',
         'To pay far more than something is worth.',
         'We paid through the nose for the last-minute air freight.',
         '临时加急的空运，我们被狠狠宰了一刀。',
         '口语，抱怨用；正式邮件说 the freight surcharge was much higher than quoted。'),
        ('break even', '收支相抵；保本',
         'To make neither a profit nor a loss.',
         'At 8,000 units we break even; above that we start making a margin.',
         '8,000 台刚好保本，再往上才有利润。',
         'break even（动词）/ break-even（形容词、名词）。谈目标价与起订量时常算这个点。'),
        ('in the red', '亏损；赤字',
         'Losing money; showing a loss.',
         'The project stayed in the red for two quarters before it turned around.',
         '这个项目连亏两个季度才扭亏。',
         '反义 in the black（盈利）；口语说 be in the red，正式报告用 operating at a loss。'),
        ('cost an arm and a leg', '贵得离谱',
         'To be extremely expensive.',
         'Same-day courier would cost an arm and a leg for 30 cartons.',
         '30 箱走当天件，运费贵得离谱。',
         '口语夸张说法；正式比价写 the courier charge is much higher than standard。常用 it costs / would cost。'),
    ]),
    ('people', '职场与人', 'roles, effort, careers', [
        ('call the shots', '拍板；说了算',
         'To be the person who makes the decisions.',
         'Their purchasing manager calls the shots on suppliers, not the sales rep.',
         '选供应商是他们的采购经理拍板，不是业务员。',
         '口语，不涉及「开枪」；正式表达用 the decision-maker。'),
        ('one’s hands are tied', '权限受限；做不了主',
         'Unable to act because of rules or other people’s authority.',
         'My hands are tied on the deposit — head office approves anything above 20%.',
         '定金这块我做不了主，超过 20% 得总部批。',
         'one’s hands are tied；委婉拒绝请求时的好说法，比 I can’t 更柔。'),
        ('go the extra mile', '多走一步；额外多做一些',
         'To make a special effort beyond what is expected.',
         'The team went the extra mile to get the samples to Frankfurt before the fair.',
         '团队多使了一把劲，赶在展会前把样品送到法兰克福。',
         '夸人、自我总结均可用；别写成 go the extra miles。'),
        ('learn the ropes', '熟悉门道；上手',
         'To learn how a job or process works.',
         'New export sales staff spend two weeks learning the ropes in the warehouse.',
         '新来的外贸业务要先在仓库学两周门道。',
         'learn / know the ropes；比 learn the job 地道。'),
        ('a glass ceiling', '玻璃天花板；看不见的晋升上限',
         'An invisible barrier that stops some people from advancing at work.',
         'She broke the glass ceiling and became the first female plant manager.',
         '她顶破玻璃天花板，成了厂里第一位女厂长。',
         '固定搭配 break / hit the glass ceiling；谈性别、资历不公时用。'),
        ('a yes man', '唯唯诺诺的人；只会点头的人',
         'A person who always agrees with their boss or superior.',
         'We need honest feedback from the factory, not a yes man.',
         '我们需要工厂讲实话，不要一个只会点头的人。',
         '贬义，复数为 yes men；别拿来当面说同事。'),
        ('pull one’s weight', '尽自己那份力',
         'To do your fair share of the work.',
         'Everyone on the project pulled their weight to get the samples out on time.',
         '项目组每个人都出了自己那份力，样品才按时寄出。',
         'pull one’s weight；否定 not pulling one’s weight 常用来表达不满，当面说注意分寸。'),
        ('wear many hats', '身兼多职',
         'To have several different roles or responsibilities.',
         'In a small export team, most people wear many hats.',
         '小外贸团队里，多数人都是身兼多职。',
         'wear many hats（过去式 wore）；描述小团队、初创公司常见，也可说 wear several hats。'),
        ('the go-to person', '首选对接人；找他就对了',
         'The person people trust and ask for a particular type of question or task.',
         'She is our go-to person for certification questions.',
         '认证方面的问题，找她就对了。',
         'go-to person / go-to contact；后面接 for + 领域。介绍同事给客户时很自然。'),
    ]),
]

CFG = dict(
    key='idioms', dir='idioms', home='/idioms/',
    brand_sub='外贸英语 · 习语卡片',
    nav=[
        ('/', '首页'), ('/email/', '邮件英语'), ('/email/templates', '模板库'),
        ('/email/phrases', '句式库'), ('/glossary/', '行业词汇'), ('/idioms/', '习语卡片'),
        ('/practice', '自测'),
    ],
    foot_desc='外贸英语学习站 · 配套资料。习语卡片页：从商务英语习语词表里挑出外贸往来最常用的 60 张卡片，按谈判、进度、风险、沟通、成本、职场六类排，正面是习语与中文意思，点开有英文释义、例句与用法提醒；收藏与筛选状态记在本机。',
    foot_nav=[
        ('/', '首页'), ('/idioms/', '习语卡片'), ('/glossary/', '行业词汇'),
        ('/email/', '邮件英语'), ('/email/templates', '模板库'), ('/email/phrases', '句式库'),
        ('/expo/', '展会与客户拜访'), ('/calls/', '电话与视频会议'), ('/outreach/', '客户开发与跟进'),
        ('/contracts/', '合同与条款'), ('/culture/', '跨文化沟通'), ('/docs/', '单证与物流'),
        ('/practice', '自测'),
    ],
    foot_notes=[
        '内容基础：习语词条取自 Lingo Mastery《The Business English Vocabulary Builder》（2020）的商务习语表，中文意思、英文释义、例句与用法提示为本站按外贸场景自写改写，非原书译文。例句中的公司、价格、数量与日期均为虚构，仅作写法演示。',
        '用法提示：习语适合电话、展会、邮件正文的轻松段落；报价单、合同条款、正式索赔函请用平实术语。释义以 Oxford / Cambridge 等词典的商务义项为准，不同地区（美式 / 英式）用法略有差异。',
    ],
)


def esc(s):
    return (s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
             .replace('"', '&quot;'))


def card_html(idx, cat, item):
    term, cn, def_, ex, ex_cn, note = item
    return """    <article class="idiom-card" data-id="i%d" data-cat="%s">
      <div class="ic-top">
        <span class="ic-cat">%s</span>
        <button class="icon-btn fav-btn" type="button" aria-pressed="false" title="收藏这张卡片" aria-label="收藏 %s">★</button>
      </div>
      <h3 class="ic-term">%s</h3>
      <p class="ic-cn">%s</p>
      <button class="ic-more" type="button" aria-expanded="false">看释义与例句 <span aria-hidden="true">▾</span></button>
      <div class="ic-body" hidden>
        <p class="ic-def"><b>释义</b> %s</p>
        <p class="ic-ex">%s</p>
        <p class="ic-ex-cn">%s</p>
        <p class="ic-note"><b>用法</b> %s</p>
      </div>
    </article>
""" % (idx, cat, CATS_BY[cat], esc(term), esc(term), esc(cn), esc(def_),
       '“%s”' % esc(ex), esc(ex_cn), esc(note))


CATS_BY = {c[0]: c[1] for c in CATS}
CATS_EN = {c[0]: c[2] for c in CATS}

TOTAL = sum(len(c[3]) for c in CATS)


def build():
    chips = ['      <button class="chip on" type="button" data-cat="all">全部</button>']
    for ck, cname, _, items in CATS:
        chips.append('      <button class="chip" type="button" data-cat="%s">%s</button>' % (ck, cname))

    blocks = []
    idx = 0
    for ck, cname, cen, items in CATS:
        cards_ = []
        for it in items:
            idx += 1
            cards_.append(card_html(idx, ck, it))
        blocks.append("""      <section class="idiom-cat" data-cat="%s" aria-labelledby="cat-%s">
        <div class="idiom-cat-head">
          <h2 id="cat-%s">%s <span class="ic-cat-en">%s</span></h2>
          <span class="ic-cat-count">%d 张</span>
        </div>
        <div class="idiom-grid">
%s        </div>
      </section>
""" % (ck, ck, ck, cname, cen, len(items), ''.join(cards_)))

    main = """  <section class="hero" style="padding:52px 0 24px">
    <div class="shell">
      <p class="eyebrow">配套资料 · 习语卡片</p>
      <h1 style="font-size:clamp(26px,3.4vw,38px)">%d 张商务习语卡片</h1>
      <p class="lead">
        商务英语里真正让人「像行内人」的，往往不是生词，而是习语：<em>ballpark figure</em>、<em>on the same page</em>、<em>back to square one</em>。
        这 %d 张卡片从商务习语词表里挑出外贸往来最常用的部分，按谈判议价、进度时间、风险问题、沟通会议、成本收益、职场与人六类排好。
        先看正面猜意思，点开看释义、例句与用法，再决定要不要收进自己的句子库。
      </p>
      <p class="ic-tip">
        怎么用：点卡片上的「看释义与例句」展开；点 ★ 收藏；顶部可按类别筛选或直接搜中文、英文、例句。
      </p>
    </div>
  </section>

  <div class="shell" style="padding-bottom:64px">
    <input class="search-input" id="idiom-search" type="search" placeholder="搜习语、中文或例句，如 ballpark / 底线 / lead time" autocomplete="off" />
    <div class="filters">
%s
      <button class="chip" type="button" id="idiom-only-fav" aria-pressed="false">只看收藏 ★</button>
      <button class="chip" type="button" id="idiom-toggle-all" aria-pressed="false">全部展开</button>
      <span class="hint" id="idiom-count" style="align-self:center;font-size:12.5px;color:var(--color-text-muted)"></span>
    </div>

    <div id="idiom-list">

%s    </div>
    <p id="idiom-empty" hidden style="text-align:center;color:var(--color-text-muted);padding:24px 0">没有匹配的卡片，换个关键词试试。</p>
  </div>

  <section class="section" id="scenes">
    <div class="shell">
      <div class="section-head">
        <h2>习语用在哪：三个场合的分寸</h2>
        <span class="hint">场合不对，再地道的习语也会扣分</span>
      </div>
      <div class="table-wrap">
        <table>
          <thead><tr><th>场合</th><th>习语强度</th><th>适合举的例子</th><th>注意</th></tr></thead>
          <tbody>
            <tr><td><b>电话 · 展会 · 寒暄</b></td><td>轻松习语没问题</td><td>get the ball rolling、touch base、ballpark figure</td><td>拉近距离用；一条录音/一次对话里一两个就够。</td></tr>
            <tr><td><b>邮件正文</b></td><td>中性、点到为止</td><td>keep me in the loop、on the same page、back to square one</td><td>标题和第一句保持平实；习语放在正文说明或总结处。</td></tr>
            <tr><td><b>报价单 · 合同 · 索赔函</b></td><td>基本不用</td><td>—（改用 quote、lead time、delay、claim）</td><td>习语有歧义风险，正式文书里写确切术语和数字。</td></tr>
          </tbody>
        </table>
      </div>
      <div class="callout callout--tip" style="margin-top:20px">
        <span class="co-title">三条提醒</span>
        <p>① 一封邮件最多一个习语，堆多了像在炫技；② 拿不准对方是否熟悉时，先用平实词把意思说清，再补一句习语；③ 习语会过时，五年以上的老说法（如 <em>snail mail</em>）在跨代沟通里可能反而不自然。</p>
      </div>
    </div>
  </section>
""" % (TOTAL, TOTAL, '\n'.join(chips), ''.join(blocks))

    html = T.doc(CFG, PAGE_PATH,
                 '商务习语卡片 · %d 张外贸高频习语 | 外贸英语学习站' % TOTAL,
                 '%d 张商务英语习语卡片：谈判议价、进度时间、风险问题、沟通会议、成本收益、职场与人六类；正面习语与中文意思，点开有英文释义、外贸例句与用法提醒，可按类别筛选、搜索并收藏。' % TOTAL,
                 main)
    html = html.replace('</head>', '<link rel="stylesheet" href="/assets/css/idioms.css" />\n</head>', 1)
    fp = T.write(SLUG, html)
    print('wrote', fp, 'cards =', TOTAL)
    return TOTAL


if __name__ == '__main__':
    build()
