"""Original buyer guides and service pages. Render real HTML with no JS dependency."""
from html import escape
P='/services/partner-channel-development/'
D='/services/outsourced-business-development/'
G='/insights/referral-vs-integration/'
META={
 P: ('B2B Channel Partner Development','Build a B2B partner channel with an outsourced team. Research and recruit partners, coordinate launches and activate existing relationships.','Partner channel development'),
 D: ('Outsourced B2B Business Development','Test a B2B customer segment with a hands-on business development team. Identify target accounts, validate buyer interest and agree on qualified next steps.','Outsourced business development'),
 G: ('Referral vs Embedded Partnership','When is a B2B referral enough, and when is an embedded integration worth pursuing? Compare buyer need, customer friction, economics, readiness and measurement.','Referral vs integration'),
}

def link(label,url):return '<a href="'+escape(url,quote=True)+'">'+escape(label)+'</a>'

def related(label,items):
 return '<nav aria-label="'+escape(label,quote=True)+'" class="buyer-related"><p class="eyebrow">'+escape(label)+'</p><ul>'+''.join('<li>'+link(n,u)+'</li>' for n,u in items)+'</ul></nav>'

def intro(kicker,title,copy,cta,url):
 return f'<section class="buyer-intro"><div class="shell"><p class="eyebrow">{kicker}</p><h1>{title}</h1><p class="buyer-lead">{copy}</p><a class="button primary" href="{url}">{cta}</a></div></section>'

def block(n,title,body):
 return '<section class="buyer-block"><div class="buyer-section-head"><span aria-hidden="true">'+n+'</span><h2>'+title+'</h2></div><div class="buyer-section-copy">'+body+'</div></section>'

def list_items(items):
 return '<dl class="buyer-facts">'+''.join('<div><dt>'+label+'</dt><dd>'+copy+'</dd></div>' for label,copy in items)+'</dl>'

def qas(items):return '<div class="buyer-answers">'+''.join('<section><h3>'+q+'</h3><p>'+a+'</p></section>' for q,a in items)+'</div>'

def finish(ctatext,url,items):
 return related('Keep exploring',items)+f'<a class="button primary" href="{url}">{ctatext}</a>'

def partner():
 hero=intro('Channel development','Build a partner channel your team can run','The businesses already serving your customer may be your best route to more buyers. We help you find the right partners, test the opportunity and move relationships forward.','Discuss your partner channel','/contact/?interest=channel-development')
 body=block('01','Where we can help',list_items([
 ('Find and recruit partners','Research which businesses serve your buyer, why they would make the introduction and who can make the decision. Then take that proposition to them.'),
 ('Move signed deals toward launch','Align the customer experience, commercial terms, tracking and responsibilities. Make clear what each side still needs to deliver.'),
 ('Grow existing relationships','Review partner activity, identify where customers stop moving and agree on next steps with the people who own the relationship.')]))
 body+=block('02','Start with fit, not partner count','<p>Start with what your product can deliver and when the buyer needs it. A referral may be enough; some opportunities need a stronger placement or an in-product experience. We prioritize the accounts and use conversations to test the assumptions.</p>'+link('Compare referrals and embedded partnerships',G))
 body+=block('03','Choose the scope',list_items([
 (link('Channel development','/services/#channel-development'),'Test one partner category and offer. Keep the prioritized account map, messaging, market feedback and qualified next steps.'),
 (link('Partner launch and growth','/services/#partner-launch'),'Work through a signed deal or an underused partnership. Keep a launch or activation plan with owners, dependencies and ways to measure progress.'),
 (link('Embedded growth team','/services/#embedded-team'),'Bring in ongoing execution when the channel needs a day-to-day owner, not just a plan.')]))
 body+=block('04','What makes the work useful','<p>You need a product customers can buy, access to the people who can approve the offer and someone who can deliver once a partner is ready. Together we agree which relationships to pursue and which outcomes matter.</p><p>A useful measure depends on the model: a qualified conversation during discovery, a launch dependency cleared, a tracked referral, or an actual customer action after launch. An introduction alone is not revenue.</p>')
 body+=block('05','Common questions',qas([
 ('Can we start without a partner program?','Yes. Compare potential routes first with Growth Strategy &amp; Mapping. A channel development project can then test the most credible category.'),
 ('Will we only receive partner lists?','No. Scope can include research, outreach, commercial conversations and launch coordination. Your team retains the account context and agreed next steps.'),
 ("Can you help with existing partners that aren't producing?",'Yes, where the arrangement and product are still a fit. We diagnose where activity stalls, agree on an activation plan and measure what happens next.')]))
 return hero+'<div class="shell buyer-content">'+body+finish('Discuss your partner channel','/contact/?interest=channel-development',[('See how we work','/approach/'),('Test a customer segment directly',D),('Compare all services','/services/')])+'</div>'

def direct():
 hero=intro('Direct business development','Test a new market before you build a sales team','Before you staff a new market, learn whether its buyers need what you sell. We help you select a segment, find accounts with a reason to buy and take a defined offer into real conversations.','Discuss your target market','/contact/?interest=direct-gtm')
 body=block('01','Get clarity through real conversations',list_items([
 ('Select the right accounts','Review the product, buyer needs and commercial triggers. Build a named-account plan with a specific reason to approach each priority business.'),
 ('Test the response','Develop a relevant proposition, reach the people involved in the buying decision and refine the message as you learn.'),
 ('Qualify the next step','Separate a real opportunity from a positive reply. Capture the need, stakeholders, objections and next action your sales team can advance.')]))
 body+=block('02','Decide what to pursue, change or stop','<p>An outbound campaign cannot fix a product that cannot serve the buyer. A focused test gives you better information before a bigger sales investment. Review the quality of conversations and their next steps, not just the number of emails sent.</p>')
 body+=block('03','Choose the scope',list_items([
 (link('Growth strategy and mapping','/services/#growth-strategy'),'If the route is unclear, compare segments and routes to market first. Keep the evidence, commercial hypothesis and prioritized plan.'),
 (link('Direct GTM development','/services/#direct-gtm'),'If you know the product and segment, test your message with named accounts. Keep the account plan, buyer feedback and recommended next moves.'),
 (link('Embedded growth team','/services/#embedded-team'),'Consider an ongoing operating team if the work needs an owner beyond the test.')]))
 body+=block('04','What we need to begin','<p>A product your team can deliver, a buyer problem worth solving, a sponsor who can approve the offer and an owner for follow-up. Before outreach, we agree on target criteria, access to product expertise, commercial boundaries and success measures. You keep the account and relationship history.</p>')
 body+=block('05','Common questions',qas([
 ('How is this different from lead generation?','The work starts with a commercial hypothesis and account fit, not just a list or activity target. Outreach tests whether the segment, offer and buying process support a viable opportunity.'),
 ('Do you take over our sales team?','No. We agree who owns follow-up, qualification, proposals and closing. The right scope depends on your team’s existing capacity.'),
 ('What if a partnership would reach these buyers more effectively?','Compare the direct route with the partner route. If another business already reaches the buyer at the right moment, a partner channel test may make more sense.')]))
 return hero+'<div class="shell buyer-content">'+body+finish('Discuss your target market','/contact/?interest=direct-gtm',[('Explore partner channel development',P),('See our approach to market testing','/approach/'),('Compare all services','/services/')])+'</div>'

def guide():
 hero=intro('Field guide / Channel development','Referral or integration? Choose the right partnership model','Start with a referral when the buyer can move between businesses without meaningful friction. Consider embedding your service when delivering it inside a partner’s product materially improves the customer experience and the opportunity justifies the extra work.','Use the decision checklist','#decision-checklist')
 body=block('01','The difference matters',list_items([
 ('Listing','A directory or resource page makes your offer discoverable. The buyer must find it and take the next step.'),
 ('Referral','The partner directs an interested buyer to you through an introduction, tracked link or agreed handoff. Your team generally owns the subsequent buying experience.'),
 ('Embedded partnership','A buyer encounters or receives your service within the partner’s product or workflow. Commercial terms, delivery, tracking and responsibilities must support that deeper arrangement.')]))
 body+='<div id="decision-checklist">'+block('02','Five questions before you decide',list_items([
 ('Buyer need','When does the buyer need the service, and does the partner reach them then? Check buyer conversations and the actual product workflow.'),
 ('Customer friction','Would the handoff cause delay or confusion that an in-product experience solves? Map the steps, drop-off points and support issues.'),
 ('Commercial fit','Why would both businesses keep supporting the offer? Compare pricing, acquisition cost, conversion and contribution assumptions where known.'),
 ('Implementation readiness','Who owns product, engineering, commercial approvals, legal review and launch on each side? Name the owners and dependencies before proposing a build.'),
 ('Measurement','Can both sides distinguish interest, referrals and completed customer actions? Agree on tracking, definitions and reporting ownership.')]))+'</div>'
 body+=block('03','What the answers suggest',list_items([
 ('Start with discovery','If the moment of need or access to the buyer is uncertain, learn more before choosing a deal structure.'),
 ('Test a referral','Choose a simple handoff when it works for the buyer and both sides can track outcomes. A referral test can show demand; it does not prove a later integration will pay off.'),
 ('Scope an embedded model','Pursue a deeper arrangement when customer friction matters, distribution and economics justify the investment, and both teams can deliver.'),
 ('Pause or redesign','If economics, tracking or ownership remain unclear, fix that before either team commits resources.')]))
 body+=block('04','Take this to the next partner conversation','<ul><li>The buyer need and what triggers it</li><li>Why each business benefits</li><li>The proposed customer journey and handoff</li><li>The people and systems needed to deliver it</li><li>What progress looks like and how to measure it</li></ul><p>Bring a proposition specific enough to discuss, but leave room for what the partner knows about the buyer.</p>')
 body+=block('05','Common questions',qas([
 ('Does every technology partnership need an API integration?','No. The commercial objective and customer journey determine the model. A listing or referral can be appropriate if it reaches the buyer at the right time.'),
 ('Can a referral become embedded later?','Yes, if evidence supports a deeper arrangement and both sides can justify and deliver the additional work.'),
 ('How do you know an integration is worth building?','Compare expected incremental customer value with the commercial and operational costs. Validate the key assumptions and owners with both teams. A signed agreement alone does not establish a return.')]))
 return hero+'<article class="shell buyer-content" aria-label="Channel development decision guide">'+body+finish('Discuss a partner opportunity','/contact/?interest=channel-development',[('See how we develop partner channels',P),('See the commercial approach','/approach/'),('Compare all services','/services/')])+'</article>'

PAGES={P:partner,D:direct,G:guide}
