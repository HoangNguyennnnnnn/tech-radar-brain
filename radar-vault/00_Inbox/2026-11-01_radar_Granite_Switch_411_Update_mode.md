---
type: rss-capture
created: 2026-11-01
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://huggingface.co/blog/ibm-granite/granite-switch-4-1-1
published: "Thu, 29 Oct 2026 13:37:07 GMT"
---

# Granite Switch 4.1.1 — Update models like you update software

> Nguồn: https://huggingface.co/blog/ibm-granite/granite-switch-4-1-1 · 📅 Thu, 29 Oct 2026 13:37:07 GMT

Back to Articles 
 Granite Switch 4.1.1 — Update models like you update software 
 Community Article Published
 October 29, 2026 
 
 
 Upvote 24 
 
 
 
 
 
 
 
 
 
 
 
 
 Kate Soule katesoule 
 
 
 
 ibm-granite 
 
 
 Luis A Lastras GrizleeBer 
 
 
 
 ibm-granite 
 
 
 Subhajit Chaudhury subhajit1412 
 
 
 
 ibm-granite 
 
 
 Abraham Daniels abedaniels 
 
 
 
 ibm-granite 
 
 
 
 
 
 
 
 
 Just over a week ago, we released Granite Switch 4.1 , showing that our modular Switch architecture lets you configure a language model with specialized, cache-efficient adapters — adding new expertise on a single endpoint. 
 Granite Switch 4.1.1 is a patch release. The version number means what it means in software: fully backwards compatible with 4.1, no migration, incremental improvements under the hood. 
 Updated Granite Speech ASR model — multilingual speech-to-text across 10 languages with native punctuation and capitalization, so transcripts are ready for downstream models without a formatting pass. 
 Updated Decision adapter in granitelib-core — featuring improved overall performance on the Jev Decision Index test set. 
 While we are excited about these new features, what is notable is the speed and efficiency with which our teams could release this update. Apart from training the new ASR model and Decision adapter, nothing was recomputed: the base model is untouched. You compose the latest adapters you want and deploy. 
 This pattern can power far more than patch releases to an IBM-provided model. We're working on tutorials and an Adapter SDK so developers and third-party providers can build their own adapters — iterate on versions, test features, and ship updates the way you ship software. More soon. 
 Until then, test out our latest models , and try out the new multilingual and punctuation capabilities powering our Speech-to-Decisions demo. 
 
 
 
 Models mentioned in this article 3 
 
 
 
 
 
 
 
 
 
 
 
 
 
 Spaces mentioned in this article 1 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 Collections mentioned in this article 1 
 
 
 
 
 
 
 
 
 More from this author 
 
 
 
 
 
 Granite Speech 5.0: Transcribe, Translate, and Attribute more Accurately and Faster 
 
 
 
 36 
 October 21, 2026 
 
 
 
 
 
 
 
 
 Granite Switch 4.1: Chat, Decisions, and Speech from One Endpoint 
 
 
 
 80 
 October 15, 2026 
 
 
 
 
 
 
 Community 
 
 
 jinx099 
 about 16 hours ago 
 
 
 
 📱 Dica valiosa para quem precisa entrar em contato com a LATAM Airlines! 
 🔰 Já salva essa informação e compartilha com quem precisa — dica boa é dica compartilhada! 🚀 📞 Central de Atendimento Prioritário LATAM Brasil 24 Horas: • +55 (61) 3142-0712 (Atendimento direto para todo o Brasil e São Paulo) 🔢 Como agilizar o seu atendimento 24h: Ligue diretamente para (61) 3142-0712. Tenha em mãos seu CPF, RG ou o código da reserva LATAM para acelerar o processo. Siga o menu de voz rápido para ser direcionado ao setor de voos ou suporte. Pronto! Agora é só aguardar para falar com um atendente. 😊 ⚠️ Importante: Se você procura o Telefone LATAM Airlines 0800 ou precisa de suporte no Brasil e em São Paulo a qualquer hora do dia, salve este número! Utilize para resolver dúvidas, alterações, cancelamentos, remarcações ou problemas com bagagem sem complicações. 🚨 Dica de Ouro: Sempre anote o número de protocolo no início da chamada. Ele é a sua garantia e prova valiosa perante o direito do consumidor! #TelefoneLATAM #LATAMBrasil #LATAM0800 #LATAM24Horas #atendimento #passageiroaereo #dicasdeviagem #direitodoconsumidor #voocancelado #vooatrasado 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 Upload images, audio, and videos by dragging in the text input, pasting, or clicking here . 
 Tap or paste here to upload images 
 
 
 · Sign up or log in to comment 
 
 
 
 
 
 
 Upvote 24 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 Models mentioned in this article 3 
 
 
 
 
 
 
 
 
 
 
 
 
 
 Spaces mentioned in this article 1 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 Collections mentioned in this article 1
