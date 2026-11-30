# coding: utf-8
from pathlib import Path
import json, html, os
R=Path(__file__).resolve().parents[1]
def write(p,s):
 p=R/p;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s)
def esc(s):return html.escape(s,quote=True)
cfg=json.loads((R/'site.json').read_text())
apps=cfg['apps']
def page(path,lang,title,body,other):
 depth=len(Path(path).parts)-1;pre='../'*depth
 en=lang=='en';home=pre+('en/index.html' if en else 'index.html');contact=pre+('en/contact.html' if en else 'contact/index.html');privacy=pre+('en/privacy.html' if en else 'privacy/index.html')
 s=f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{esc(title)} — mmLAB"><meta name="color-scheme" content="light"><title>{esc(title)} | mmLAB</title><link rel="stylesheet" href="{pre}assets/css/style.css"><script defer src="{pre}assets/js/site.js"></script></head><body><a class="skip" href="#main">{'Skip to content' if en else '本文へ'}</a><header class="header"><a class="brand" href="{home}">mmLAB</a><nav aria-label="{'Main navigation' if en else 'メインナビゲーション'}"><a href="{home}#apps">Apps</a><a href="{contact}">Contact</a><span class="languages"><a href="{pre+other if en else '#'}" lang="ja" {'aria-current="page"' if not en else ''}>JP</a><span aria-hidden="true">/</span><a href="{pre+other if not en else '#'}" lang="en" {'aria-current="page"' if en else ''}>EN</a></span></nav></header><main id="main">{body.replace('@ROOT@',pre)}</main><footer><a class="brand" href="{home}">mmLAB</a><nav aria-label="Footer"><a href="{home}">Home</a><a href="{contact}">Contact</a><a href="{privacy}">Privacy Policy</a></nav><small>Copyright © <span data-year>2026</span> mmLAB</small></footer></body></html>'''
 write(path,s)
def contact_url(en,a):return '@ROOT@'+('en/contact.html' if en else 'contact/index.html')+'?app='+a['id']
def policy_url(en,a):
 return esc(a.get("privacyUrl") or ("@ROOT@apps/"+a["id"]+"/privacy"+("-en" if en else "")+".html"))
def links(en,a):
 store=f'<a class="button" href="{esc(a["storeUrl"])}">App Store ↗</a>' if a['storeUrl'] else '<span class="coming">Coming Soon</span>'
 return store+f'<div class="links"><a href="{policy_url(en,a)}" class="button">{ "Privacy Policy" if en else "プライバシーポリシー" }</a><a class="button" href="{contact_url(en,a)}">{ "Contact" if en else "お問い合わせ" } ↗</a></div>'
for en in (False,True):
 lang='en' if en else 'ja'
 cards=''
 for a in apps:
  name=a['nameEn' if en else 'name'];desc=a['descriptionEn' if en else 'description']
  cards+=f'<article class="app-card"><a href="@ROOT@apps/{a["id"]}/{"index-en.html" if en else "index.html"}"><img class="icon" src="@ROOT@{a["icon"]}" width="112" height="112" alt="{esc(name)}"><h3>{esc(name)}</h3></a><p>{esc(desc)}</p>{links(en,a)}</article>'
 hero=f'''<section class="hero"><p class="eyebrow">Independent apps & games</p><h1>mmLAB</h1><h2>{'Small ideas. Made real.' if en else '小さなアイデアを、かたちに。'}</h2><p>{'A little more useful. A little more fun.<br>mmLAB is an independent lab creating games and apps.' if en else '日常をちょっと便利に、ちょっと楽しく。<br>mmLABは、ゲームやアプリを制作する個人開発ラボです。'}</p></section><section class="apps section" id="apps"><div class="section-heading"><h2>Apps & Games</h2><span>01 — {len(apps):02}</span></div><div class="grid">{cards}</div></section>'''
 page('en/index.html' if en else 'index.html',lang,'Home',hero,'index.html' if en else 'en/index.html')
 email=cfg['contactEmail']
 contact=f'''<section class="document"><p class="eyebrow">mmLAB Support</p><h1>{'Get in touch.' if en else 'お問い合わせ'}</h1><p class="lead">{'Questions, feedback, or a little help.' if en else '使い方のご質問、不具合の報告、ご意見・ご要望など。'}</p><label for="app">{'App' if en else '対象のアプリ'}</label><select id="app"><option value="">{'Other inquiries' if en else 'その他のお問い合わせ'}</option>{''.join(f'<option value="{a["id"]}">{esc(a["nameEn" if en else "name"])}</option>' for a in apps)}</select><div class="contact-box" data-contact data-email="{esc(email)}"><p data-contact-status>{esc(email) if email else ('Contact email has not been configured. Support is not yet available.' if en else '連絡先メールアドレスは準備中です。現在、このサイトからお問い合わせを送信できません。')}</p><a class="button" data-mail hidden>{'Open email app' if en else 'メールで問い合わせる'} ↗</a></div><p class="muted">{'For bug reports, please include your device, OS version, app version, and steps to reproduce. Do not include sensitive information.' if en else '不具合の際は、端末名・OSのバージョン・アプリのバージョン・発生手順をお知らせください。個人情報や機密情報は記載しないでください。'}</p></section>'''
 page('en/contact.html' if en else 'contact/index.html',lang,'Contact',contact,'contact/index.html' if en else 'en/contact.html')
 policylist='<section class="document"><p class="eyebrow">Privacy</p><h1>Privacy Policy</h1><p>'+('Choose an app.' if en else 'アプリごとのプライバシーポリシーをご確認ください。')+'</p><ul class="policy-list">'+''.join(f'<li><a href="{policy_url(en,a)}">{esc(a["nameEn" if en else "name"])} ↗</a></li>' for a in apps)+'</ul></section>'
 page('en/privacy.html' if en else 'privacy/index.html',lang,'Privacy Policy',policylist,'privacy/index.html' if en else 'en/privacy.html')
 for a in apps:
  base='apps/'+a['id']+'/'
  name=a['nameEn' if en else 'name'];desc=a['descriptionEn' if en else 'description']
  page(base+('index-en.html' if en else 'index.html'),lang,name,f'<section class="document app-detail"><img class="icon" src="@ROOT@{a["icon"]}" width="112" height="112" alt=""><p class="eyebrow">mmLAB Apps & Games</p><h1>{esc(name)}</h1><p class="lead">{esc(desc)}</p>{links(en,a)}</section>',base+('index.html' if en else 'index-en.html'))
  sections=''.join(f'<section><h2>{esc(s["titleEn" if en else "title"])}</h2><p>{esc(s["en" if en else "ja"])}</p></section>' for s in a['privacy'])
  policy=f'<article class="document policy"><p class="eyebrow">Privacy Policy</p><h1>{esc(name)}</h1><aside class="notice">'+('Draft — confirmation required before publication. This document does not establish verified data practices.' if en else '公開前の確認が必要な下書きです。実際のデータの取り扱いを確認し、以下の項目を確定してから公開してください。')+'</aside><p class="muted">'+('Effective date: To be confirmed<br>Last updated: To be confirmed' if en else '制定日：公開前に確定<br>最終更新日：公開前に確定')+f'</p>{sections}<section><h2>{"Contact" if en else "お問い合わせ先"}</h2><p>mmLAB</p><a href="{contact_url(en,a)}">'+('Contact details' if en else 'お問い合わせ窓口')+'</a></section></article>'
  if a.get('privacyConfirmed'):
   start=policy.index('<aside');end=policy.index('</aside>',start)+len('</aside>');policy=policy[:start]+policy[end:]
  policy=policy.replace('Effective date: To be confirmed', 'Effective date: '+esc(a.get('effectiveDate') or 'To be confirmed')).replace('Last updated: To be confirmed', 'Last updated: '+esc(a.get('updatedDate') or 'To be confirmed')).replace('制定日：公開前に確定','制定日：'+esc(a.get('effectiveDate') or '公開前に確定')).replace('最終更新日：公開前に確定','最終更新日：'+esc(a.get('updatedDate') or '公開前に確定'))
  supplied=a.get('policyHtmlEn' if en else 'policyHtmlJa')
  if supplied:
   policy='<article class="document policy"><p class="eyebrow">Privacy Policy</p>'+supplied+'<p class="muted">'+('Last updated: ' if en else '最終更新：')+esc(a.get('updatedDate',''))+'</p></article>'
  page(base+('privacy-en.html' if en else 'privacy.html'),lang,name+' — Privacy Policy',policy,base+('privacy.html' if en else 'privacy-en.html'))
print('Built static pages.')
