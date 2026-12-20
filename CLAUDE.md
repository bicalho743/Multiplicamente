# MultiplicaMente

Trabalho no PC: ver bicalho743/meu-enxoval-em-dia/docs/CLAUDE-NO-PC.md

App de tabuada para crianças. Responda em português, passo a passo e sem jargão.

## Dados do app
- Tipo: Capacitor (app web em `www/`, projetos nativos em `ios/` e `android/`). Não usa Expo.
- Bundle / pacote: `com.solano.multiplicamente`
- App Store Connect: app id `6833585676`
- Codemagic: appId `6af482847e217e7e1a698645`
- Versão atual no código: iOS 1.0.33, Android 1.0.32 (19/12/2026). Na loja: iOS 1.0.33 (no ar desde 19/12); Android 1.0.28 (1.0.32 em análise do Google desde 18/12).
  A versão fica em `ios/App/App.xcodeproj/project.pbxproj` (MARKETING_VERSION) e
  `android/app/build.gradle` (versionName/versionCode); a versão da loja tem que ser igual.
- Compra dentro do app: "MultiplicaMente Premium" (`premium_unlock`, não consumível).
- Política de privacidade: https://bicalho743.github.io/Multiplicamente/privacidade.html (GitHub Pages)

## Workflows do Codemagic (`codemagic.yaml`)
- `ios-app-store`: compila o .ipa assinado e envia ao TestFlight. O número do build vem de `$PROJECT_BUILD_NUMBER`
  (conta todos os fluxos; `$BUILD_NUMBER` recomeça do 1 em cada fluxo).
- `ios-app-store-revisao`: igual ao de cima e ainda cria a versão na App Store e ENVIA PARA REVISÃO (publica sozinho se aprovado).
  Notas da versão em `release_notes.json`. Só rodar quando o Solano pedir.
- `asc-preparar-revisao`: roda `scripts/asc_preparar_revisao.py`, que preenche no App Store Connect a URL de
  privacidade, os direitos de conteúdo, a categoria, a compilação, o copyright e o contato da revisão, e
  imprime no fim o que ainda falta. Passe `REVIEW_CONTACT_PHONE` nas variables ao disparar. Não envia para revisão.
- Os dois usam a integração `Tamara ASC` e `instance_type: mac_mini_m2` (o plano não tem Linux).

## Loja
- Textos, imagens e roteiro do App Store Connect: `marketing/appstore/`.
- Contato da revisão: Solano Bicalho, contato@candeiatec.com.br. Copyright: 2026 Candeia Tec.
- Pelo site apenas: práticas de privacidade (salvar e Publicar), preços, classificação etária e o clique
  final em "Adicionar para revisão".

## Situação da revisão (atualize aqui)
- 13/11/2026: a Apple respondeu "Guideline 2.1 - Information Needed" (não é recusa; pediu informações).
- Resposta pronta em `marketing/appstore/resposta_revisao_2_1.md`: roteiro do vídeo e texto em inglês para "Notas".
- Pendente (usuário): gravar o vídeo no iPhone pelo TestFlight, subir (Drive ou YouTube não listado), criar uma
  conta de demonstração que não seja excluída, colar o texto com link/e-mail/senha em Notas, responder na
  Central de Resoluções e reenviar.
- 19/11/2026: contato do site e da política de privacidade (`index.html`, `privacidade.html`) trocado para
  contato@candeiatec.com.br (antes era o e-mail pessoal do Solano).

## Android
- O .aab assinado é gerado no computador do usuário. O keystore `multiplicamente.jks` não fica no repositório
  (está no .gitignore). Para gerar pelo Codemagic, o usuário precisa enviar o keystore em Settings → Code signing
  identities → Android keystores (reference name `multiplicamente_keystore`) e criar um workflow `android-play`.

## Ambiente do Claude Code
- Use o ambiente "Multiplicamente": nele o proxy injeta o token da API do Codemagic (header
  `x-auth-token: proxy-injected`). Disparar: POST https://api.codemagic.io/builds
  {"appId":"6af482847e217e7e1a698645","workflowId":"ios-app-store","branch":"main"};
  status: GET /builds/<id>; log de uma etapa: GET /builds/<id>/step/<buildActions[]._id>.

## Correção sem build novo (a partir da 1.0.32)
- Para HTML, CSS, JS, textos, imagens e sons de `www/`. Plugin, permissão, ícone nativo ou versão: build novo.
- Publicar (só quando o usuário pedir): `python scripts/publicar_correcao.py "o que mudou"`, depois commit e push da pasta `ota/`.
  O GitHub Pages publica em 1 a 2 min. Vale só para quem está na MESMA versão (`ota/<versão>.json`): rode com o
  `versionName` do código igual ao da loja.
- O app baixa só o que mudou, 6 s depois de abrir, e aplica na abertura SEGUINTE. Se não abrir em 20 s, volta sozinho.
- Plugin `@capgo/capacitor-updater` (grátis, modo manual, sem servidor nem estatística da Capgo). Não mude `statsUrl`,
  `updateUrl` e `channelUrl` (vazios de propósito: app infantil).
- Testado no emulador Android em 18/12 (baixou, aplicou, e uma correção quebrada foi desfeita). No iPhone ainda não.

## Regras
- Nunca envie para revisão nem publique sem o usuário pedir.
- Google Play: workflow `android-play` envia para Produção como rascunho; o envio para revisão é do Solano.
- **Play Console: use SEMPRE o perfil da Tâmara no Chrome** (deviceId 05ebe01d-2c81-4672-a3eb-1685f696f8a8; o nome
  "Browser 1/2/3" muda), **conta "Candeia Tec"** (id 6615811645453848415). Padrão definido pelo Solano em 18/12/2026.
  Não use a conta antiga "Candeia Tecs" (solanobicalho), que está vazia.
- No Play: só olhar pagamento, documento e dados bancários, nunca mexer; não mudar preço, países nem outros apps. Se pedir
  senha, código ou documento, parar e avisar.

## Onde paramos (20/12/2026)
- **iOS 1.0.33 APROVADA e no ar** desde 19/12 às 17h11 (Brasília), download grátis. Falta o Solano atualizar e testar no iPhone: abertura, tela do Premium
  com preço e lembrete diário.
- **Android 1.0.32 ainda em análise** (conferido em 20/12, sem problema apontado); loja pública na 1.0.28.
- **Play, aviso de 19/12 na conta Candeia Tec:** "Há um problema urgente com sua conta para pagamentos". É o pedido de **informações fiscais** no
  Perfil para pagamentos, para liberar o próximo repasse. Só o Solano/Tâmara preenchem; o Claude não mexe.

## Onde paramos (19/12/2026)
- **(RESOLVIDO na 1.0.33, no ar desde 19/12) iPhone: a 1.0.32 NÃO ABRE no iOS 27** (o Solano viu no iPhone dele). Causa: o Codemagic compila com o Xcode 27.2
  e, com ele, a Apple exige o ciclo de vida `UIScene`; o projeto não tinha. Comprovado no simulador iOS 27.2 (build 6b263cad6ab779f54a43d862):
  a 1.0.32 fecha sozinha, a corrigida abre. A 1.0.31 foi feita com o mesmo Xcode e deve ter o mesmo defeito. Não dá para corrigir por `ota/`.
- **Correção = iOS 1.0.33** (pronta na main; teste 6b2640e66ab779f54a43d9c1 OK; **ENVIADA PARA REVISÃO em 19/12**, com ok do Solano, build 6b2647b26ab779f54a43dbc1; "Aguardando revisão", publica sozinha se aprovada; a Apple aceitou a **revisão urgente**. Se recusar, o reenvio volta sozinho para a fila urgente. Depois de publicada: testar no iPhone do Solano a abertura, a compra e os lembretes): `SceneDelegate.swift`, `UIApplicationSceneManifest` no Info.plist e Capacitor 8.7.1.
  A janela é criada com `MainViewController` (é ela que registra compra e avaliação): não troque por `CAPBridgeViewController`.
- **Antes de mandar o iPhone para a loja, rode o fluxo `ios-testar-abertura`** (abre o app no iPhone virtual e lê a tela; não envia nada).
- O Android segue na 1.0.32; o próximo build dele já leva o Capacitor 8.7.1 (testar antes).
- **App Store: o app estava à venda por R$ 9,90** (download pago, além do Premium de R$ 9,99). Com ok do Solano, o preço do app mudou para
  **grátis (R$ 0,00) nos 175 países** em 19/12, efeito imediato. Premium (`premium_unlock`) não foi alterado. A página pública pode levar horas
  para atualizar: conferir em https://itunes.apple.com/lookup?id=6833585676&country=br (logo depois da mudança ainda dizia 9.90).
- Vendas na conta da Tâmara de 18/11 a 17/12: nenhuma unidade do MultiplicaMente. Não dá para ver 18 e 19/12 nem vendas na conta Apple antiga.
- **iOS 1.0.32 aprovada** ("Pronto para distribuição"). As 6 telas novas do iPad entraram na 1.0.33.
- **Play conferido em 19/12:** 1.0.32 ainda em análise, sem problema apontado na revisão; loja pública na 1.0.28, download grátis.
- **Aviso novo do Play na 1.0.32, prazo fev/2027:** "A otimização de código DEX está abaixo do nosso limite" (ofuscação 1%, mínimo 25%).
  Não barra a versão atual. Corrigir na próxima (ligar a otimização R8 no build de release e testar compra, avisos e Firebase).

## Onde paramos (18/12/2026)
- **Versão 1.0.32 (código pronto e no GitHub):**
  - Abertura nova com o Corujão (`#sOnb`, `ONB_STEPS` no `www/index.html`): nome, nível, tabuada difícil, meta, plano e parte
    do adulto. PIN opcional no começo. A tabuada difícil fica marcada no mapa (🎯) e pode ser treinada de graça.
  - Pio do Corujão (`playOwl`, som gerado no aparelho) e ele aparece de lado com 3, 5, 8 e 10 acertos seguidos.
  - Corrigido: em celular lento o Corujão sumia ou parava (`coruWhenPlaying`, `coruAviso`), e o Firebase às vezes não
    carregava porque os arquivos rodavam fora de ordem (`s.async = false`).
  - iOS: build #20 (6b2537e96ab779f54a4373b1) **OK em 18/12**, enviado ao TestFlight; falta testar no iPhone. 
  - **18/12, pedido do Solano: mandar a 1.0.32 para produção nas duas lojas, com as telas novas.**
  - Android: **1.0.32 (32) ENVIADA PARA REVISÃO em 18/12 à tarde** (100%, 178 países; publica sozinha se aprovada). O .aab do build #6
    (6b253d136ab779f54a437651) foi posto à mão no Play. Substituiu a 1.0.31, que estava em análise (análise reiniciada com ok do Solano).
    O robô `android-play` ainda é recusado ("The caller does not have permission", último teste: build #10, 18/12 à tarde), embora a
    `eas-play-submit@play-publisher-514514` tenha acesso ao app desde 18/12. Testar de novo a partir de 19/12; se seguir igual, rever a conta.
  - iOS: `ios-app-store-revisao` build 6b253e2e6ab779f54a4376d9 **OK: ENVIADO PARA REVISÃO em 18/12 às 11h14** ("Aguardando revisão"; publica sozinho se aprovado).
- **Play, enviadas junto com a 1.0.32:** pausar a faixa Santa_Marcelina e as 6 telas novas (mul-v2) em tablet 7", tablet 10",
  computador e Android XR.
- **App Store:** iPhone já mostra as 6 telas novas; **iPad ainda mostra as 8 antigas**. Conferido em 18/12 com a conta da Tâmara: com a versão
  "Aguardando revisão" a Apple não mostra botão para trocar as capturas. Trocar só na próxima versão, ou tirando a 1.0.32 da revisão (perde o lugar
  na fila; só com ok do Solano). As 6 do iPad estão em `marketing/2026-12-telas-loja/ipad-2064x2752/` (script `gerar_ipad.py`).
- **Masko:** 2 animações novas, "oi" e "pensa" (US$ 2,50). Saldo: US$ 1,00 (não paga outra animação, que custa US$ 1,25).
- **Conta do Play mudou:** em 16/12 os apps foram transferidos de "Candeia Tecs" (solanobicalho) para **"Candeia Tec"**,
  id 6615811645453848415, login da Tâmara (Chrome deviceId 05ebe01d-2c81-4672-a3eb-1685f696f8a8). A conta antiga está vazia.
  "Status da política" da conta nova: nenhum problema; sem aviso de pagamento na página inicial nem nas notificações
  (não abri o perfil de pagamentos). A conta de serviço `eas-play-submit@play-publisher-514514` está ativa na conta nova.
- **Android 1.0.31** foi enviado para revisão em 18/12 e substituído pela 1.0.32 no mesmo dia.
  A descrição "2 e 3 grátis" já está no ar e as 6 telas novas de telefone já estão na ficha (publicação de 15/12).
- **Aviso em aberto:** "O app precisa usar Billing 8.0.0 ou mais recente". Causa provável: a faixa Santa_Marcelina com a 1.0.17.
  Conferir se some depois que a pausa dela for enviada.
- **Ideias do app Keiki (post do @Appkittie, 18/12; abertura e plano feitos na 1.0.32):** abertura curta para os pais com o Corujão (nome, ano
  escolar, tabuada difícil), "Plano do(a) [nome]" e Premium mostrado cedo nessa parte dos pais. Manter pagamento único; não
  copiar assinatura semanal, desconto falso nem pedir nota antes de jogar.

## Onde paramos (14/12/2026)
- **14/12 noite — iOS configurado para a equipe da Tâmara (Claude, Chrome "Browser 3" = perfil da Tâmara):**
  - FSNSY7UUHF é o **Team ID** da equipe TAMARA CAVALCANTE (não é chave). Issuer ID 7b704493-011d-4bbf-9e4f-eaa464fd4c97.
  - Codemagic → Developer Portal: chave nova **"Tamara ASC"** (Key ID YZ2B845DKY, a "EAS Submit Enxoval", Gerente de
    apps; .p8 em Chaves Privadas, enviado pelo Solano). A "MultiplicaMente ASC" (VAW43SB9SJ, equipe Solano Bicalho)
    continua lá, sem uso aqui.
  - Code signing identities: certificado **tamara_distribution** (Apple Distribution, id YWWC2HGLM2 no portal, vence
    14/12/2027) e perfil **tamara_multiplicamente_app_store** ("MultiplicaMente App Store Codemagic" no portal, vence
    14/12/2027).
  - `codemagic.yaml` (commit 7a5ca2c): `ios-app-store` e `asc-preparar-revisao` usam "Tamara ASC"; `ios_signing` aponta
    para esse perfil e certificado; saiu o `--apple-id`. iOS build **#19** (6b20610c6ec480f3788ed22c) **OK**: chegou à
    Apple (processamento levou ~2 h; aviso 90076 "perda de acesso ao keychain" por causa da troca de equipe, sem efeito
    no app). **Compilação 19 escolhida na versão 1.0.31** do App Store Connect, com "O que há de novo" (sem o emoji 🛡️,
    que a Apple recusa) e a descrição corrigida para "2 e 3 grátis / Premium 4 ao 10". Salvo.
    **15/12: iOS 1.0.31 (build 19) ENVIADO PARA REVISÃO** pelo Claude, a pedido do Solano ("Aguardando revisão";
    lançamento automático depois da aprovação, para todos de uma vez). Android 1.0.31 ainda em rascunho no Play.
  - No Chrome, os perfis trocam de nome (Browser 1/2/3) a cada reconexão; o da Tâmara é o deviceId 05ebe01d-2c81-4672-a3eb-1685f696f8a8.
  - Outros apps (Meu Studio, Planner, Enxoval, Agenda MEI, Minha Diária) ainda usam "MultiplicaMente ASC" nos yaml deles.
- **14/12 noite — conferido pelo Claude:**
  - **Codemagic: a chave NÃO foi trocada ainda.** Em Settings → Integrations → Developer Portal → Manage keys há só
    "MultiplicaMente ASC (Key: VAW43SB9SJ)", a chave antiga. A chave nova da Tâmara (FSNSY7UUHF, Issuer
    7b704493-011d-4bbf-9e4f-eaa464fd4c97) não está lá, e o arquivo `AuthKey_FSNSY7UUHF.p8` não está em
    `C:\PROJETOS DIGITAIS\Chaves Privadas\` (lá só há HC8957DQAD, YZ2B845DKY e a SubscriptionKey F9BALN8HPW).
    O Claude não digita nem envia chaves: o Solano precisa colocar a chave (Manage keys → apagar a antiga → "Add
    another key" com o nome "MultiplicaMente ASC", Issuer ID, Key ID FSNSY7UUHF e o .p8).
  - Depois disso (Claude): Code signing identities → iOS certificates → "Generate certificate" (nome
    `tamara_distribution`, tipo Apple Distribution, chave "MultiplicaMente ASC"); depois iOS provisioning profiles →
    buscar/criar o perfil App Store de com.solano.multiplicamente; tirar o `--apple-id` se não for mais preciso; rodar
    `ios-app-store`; escolher o build na versão 1.0.31 do App Store Connect. Hoje existe só o certificado
    `multiplicamente_distribution` (equipe Solano Bicalho, vence 11/11/2027), que não serve para a equipe da Tâmara.
  - **Google Play:** o rascunho da Produção tinha o .aab 31 mas ainda com nome "1.0.30" e notas da 1.0.30. Trocado para
    nome **1.0.31** e as notas da 1.0.31 (pt-BR) e **salvo como rascunho**. A "Visão geral da publicação" mostra só as
    **2 mudanças da ficha** (descrição completa e capturas do telefone): a versão em rascunho só entra ali depois de
    "Avançar" → "Salvar" na tela da versão. Para mandar tudo junto: Testar e lançar → Produção → Editar versão →
    Avançar → Salvar → Visão geral da publicação → "Enviar 3 mudanças para revisão". Nada foi enviado.
- **14/12 (sessão da nuvem): TELAS NOVAS DAS LOJAS** (6 telas reais do `www/` tiradas por script que joga 5 fases
  sozinho: jornada, pergunta com combo, meta do dia, coleção, recordes, relatório dos pais; Corujão na 1 e na 4).
  Arquivos e script em `marketing/2026-12-telas-loja/`; arte pelo gerador do planner-app
  (`marketing/appstore/2026-12-telas-loja/fonte/gerar2.py multiplicamente`).
  - **Google Play (conta do Solano):** capturas do telefone trocadas e SALVAS, **NÃO enviadas** de propósito (conferido 14/12
    17h50): a Produção ainda está na 1.0.28 (2 a 6 grátis) e a 1.0.31 segue em rascunho; a descrição nova ("2 e 3 grátis") e as
    telas novas (Meta de hoje, Corujão) só batem com a 1.0.31. Enviar as 2 mudanças da ficha JUNTO com o lançamento da 1.0.31.
    A declaração de IA da ficha já estava em "Rotular" (não deu para mudar).
  - **App Store (conta da Tamara):** a 1.0.29 está "Pronto para distribuição". Criada a versão **1.0.31 em "Preparar para
    envio"** com as 6 telas (iPhone tela média, 1206x2622). Vai ao ar com o build iOS 1.0.31 (que depende da chave de API
    nova da equipe da Tamara, ver abaixo).
- **14/12 — Compilações da 1.0.31 (disparadas pelo site do Codemagic no Chrome "Browser 2"; no PC não há chave da API):**
  Android build #5 (6b1fe17b6ec480f3788e8f1c) **OK**: .aab 1.0.31 enviado ao Play, Produção, como rascunho → falta o
  Solano enviar para revisão. iOS: o .ipa 1.0.31 compila sempre; o problema é só o envio à Apple.
  - #14 e #17 (envio do Codemagic): "Unable to find Apple ID for Bundle ID" (altool do Xcode 27 não acha o app pelo
    bundle id; o build 13 de 09/12 tinha passado). #15 e #16 (envio próprio com `xcrun altool` e a chave da
    integração): a variável `APP_STORE_CONNECT_PRIVATE_KEY` não traz uma chave .p8 válida → não usar esse caminho.
  - Correção atual (commit ffb7a4a): voltou o `publishing.app_store_connect` (auth integration, sem TestFlight
    externo) + `APP_STORE_CONNECT_ALTOOL_ADDITIONAL_ARGUMENTS: "--apple-id 6833585676"` nas vars do workflow.
  - iOS build #18 (6b2010d86ec480f3788ea8e9) também falhou, agora com a resposta da Apple: "'6833585676' is not a
    valid ID" (409). Ou seja, **a chave da API da integração não enxerga mais o app**. No App Store Connect do Chrome
    "Browser 2" (solanobicalho@yahoo.com.br, equipe "Candeia Bicalho", só 1 equipe) a lista de apps mostra apenas
    "Agenda MEI" e "Minha Diária"; o MultiplicaMente não aparece e a página do app 6833585676 dá erro.
  - **Causa (Solano, 14/12): todos os apps da Apple estão agora na conta/equipe da Tamara (TAMARA CAVALCANTE).**
    A chave da integração "MultiplicaMente ASC" é da equipe antiga, e o login solanobicalho@yahoo.com.br não tem mais
    a equipe da Tamara no menu. Falta (Solano/Tamara): criar uma chave de API na equipe da Tamara (Usuários e acesso →
    Integrações → App Store Connect API → Chaves da equipe, acesso "Gerente de apps"/App Manager), guardar o .p8 em
    `C:\PROJETOS DIGITAIS\Chaves Privadas\` e trocar a chave da integração no Codemagic. Depois o Claude ajusta a
    assinatura (certificado e perfil novos da equipe da Tamara, gerados pela chave) e roda o build de novo.
    Isso vale para TODOS os apps: todos os `codemagic.yaml` usam a integração "MultiplicaMente ASC".
  Chave da API do Codemagic: o Solano vai salvar em `C:\PROJETOS DIGITAIS\Chaves Privadas\codemagic\` (nunca no repo).
- **14/12 — Versão 1.0.31 (no código, ainda não compilada nem enviada):** ideias do Duolingo aplicadas em `www/index.html`:
  lembrete diário para os pais (plugin `@capacitor/local-notifications`, liga em Config → Lembrete diário, passa pela
  verificação de adulto; agenda 7 dias, pula o dia em que já jogou, o 7º aviso diz que vai pausar; permissão de alarme
  exato removida no AndroidManifest), protetor de ofensiva (50 💎, até 2, toque no 🔥), marcos 3/7/14/30/50/100 com gemas,
  "Meta de hoje" (1, 2 ou 3 fases, +10 💎), treino grátis nas tabuadas do Premium (3 por dia, sem estrela nem criatura),
  e o Corujão (imagem `www/img/corujao.webp`) nas telas de pausa, derrota, história, ofensiva, comemoração e treino.
  Testado no navegador (`.claude/launch.json` → app-www). Notas da versão em `marketing/loja/ficha_google_play.md` e
  `marketing/appstore/textos.md`. Falta: rodar `android-play` e `ios-app-store` no Codemagic e testar no celular
  (notificação de verdade só aparece no app instalado).
- **Masko (masko.ai):** mascote "Corujão" (id 58f8335b-2bc1-4882-885a-bdf6d8286323, projeto MultiplicaMente), feito a
  partir do ícone. Pose "Acenando" + 3 animações de 5 s (US$ 1,25 cada): "Parado feliz", "Comemorando", "Incentivando".
  No app: vídeos em `www/img/anim/corujao-{parado,comemora,incentiva}.{webm,mov}` (320 px; webm para Android, mov/HEVC
  para iPhone) tocados pelo Masko player (`www/vendor/masko-player.js`, script sem build). `img.coru[data-anim]` mostra
  a imagem parada até o vídeo começar; os modais montam/desmontam o vídeo ao abrir/fechar (`coruAnimate`/`coruStop`).
  Testado no Chrome; no iPhone ainda não (HEVC). Saldo Masko depois disso: US$ 6,75.

## Onde paramos (12/12/2026)
- **12/12 — Android 1.0.30 no Play:** workflow android-play rodou com sucesso (build 6b1d3da2dbc5e115447930db). A versão
  1.0.30 (versionCode 30) está na faixa **Produção como rascunho**. Em 12/12 o Claude salvou (como rascunho) as notas
  da versão pt-BR e a descrição completa nova da ficha (2 e 3 grátis, Premium 4 ao 10), pelo Chrome "Browser 2"
  (perfil com a conta do Solano; o "Browser 1" está em outra conta Google). **Falta só o Solano enviar para revisão**
  (Visão geral da publicação → Enviar mudanças para revisão).
- **12/12:** textos "2 ao 6 grátis" trocados por "2 e 3 grátis / Premium 4 ao 10" no site (`index.html`, GitHub Pages),
  nas notas da revisão da Apple (`scripts/asc_preparar_revisao.py`, `marketing/appstore/preenchimento_app_store_connect.md`).
  JSON da conta de serviço do Play movido de Downloads para `C:\PROJETOS DIGITAIS\Chaves Privadas\google-play-service-account\`.
- **Versão 1.0.30 (commit 904ad91):** só as tabuadas 2 e 3 são grátis; Premium = 4 a 10. Perfis que já tinham estrela
  no 4, 5 ou 6 continuam com 2 a 6 (`legacyFree6()` em `www/index.html`). A tela do Premium abre direto; o ano de
  nascimento só é pedido em "Desbloquear" e "Restaurar compra". Testado no navegador.
  - iOS: build 13 do Codemagic disparado em 09/12 (workflow ios-app-store) → TestFlight. Depois: criar a versão 1.0.30
    no App Store Connect, colar a descrição e as "Novidades" de `marketing/appstore/textos.md` e enviar para revisão.
  - iOS: o build 13 compilou e estava em "Publishing" (enviando ao TestFlight) às 09/12; conferir se terminou.
  - Android: workflow `android-play` criado no `codemagic.yaml` (commit 79af5c3): assina com o keystore
    `multiplicamente_keystore`, calcula o versionCode pelo último do Play e envia para Produção como **rascunho**.
    Faltam 2 coisas do Solano antes do primeiro uso: (1) chave de upload NOVA gerada em 09/12 em
    `C:\PROJETOS DIGITAIS\Chaves Privadas\multiplicamente-upload\` (jks, `upload_certificate.pem` e senhas no
    LEIA-ME; nunca no repositório). Redefinição pedida em 09/12: a chave nova vale a partir de **11/12/2026 20:13**
    (antes disso o Play recusa .aab assinado com ela). Conferido em 09/12: keystore `multiplicamente_keystore` e
    variável `GCLOUD_SERVICE_ACCOUNT_CREDENTIALS` (grupo google_play, secreta) já estão no Codemagic. O JSON é o da
    conta `eas-play-submit@play-publisher-514514` (a mesma do EAS), que ganhou acesso ao MultiplicaMente em 09/12
    (permissões padrão, incluindo produção). **Tudo pronto: a partir de 11/12 20:13 é só rodar o workflow android-play.**
    Teste em 09/12 (build #2 android-play, commit d89bf6b): leu o versionCode 28 do Play, gerou e assinou o .aab 1.0.30
    (30) e o Play recusou só por "upload certificate ... not yet valid because it has been recently reset" (esperado).
    Corrigido no teste: `gradlew` sem permissão de execução e o `--tracks` que juntava as faixas num nome só.
    Reenvio agendado em 10/12 07:37 (build #3, commit bf82d12): todas as etapas passaram (versionCode 28 → 30, .aab 1.0.30
    assinado); o Publishing falhou de novo só por "upload certificate ... not yet valid" (esperado). Rodar depois de 11/12 20:13.
  - iOS build 13: compilou e chegou ao App Store Connect, mas o envio ao TestFlight externo falhou por falta das
    "Informações de teste" (e-mail de feedback e nome/sobrenome/telefone/e-mail do contato da revisão beta) em
    https://appstoreconnect.apple.com/apps/6833585676/testflight/test-info. O build existe e pode ser usado na versão 1.0.30.
    Itens originais: subir o .jks no Codemagic como
    `multiplicamente_keystore` (alias `multiplicamente-upload`); (2) a conta de serviço do Google
    Cloud com acesso ao app no Play Console, com o JSON salvo no Codemagic como `GCLOUD_SERVICE_ACCOUNT_CREDENTIALS`
    (grupo `google_play`). Depois, junto com a 1.0.30, trocar a descrição da ficha pela versão "2 e 3 grátis".
- **Diagnóstico de vendas (09/12, Play Console, últimos 28 dias):** 7,04 mil impressões → 101 aquisições → 65
  primeiros acessos → **4 aparelhos retidos em 7 dias**. 1 compra real (24/11, R$ 9,99, processada), então o
  faturamento funciona. Gargalo: retenção, não preço. A oferta só aparece depois de vencer 2→6 em sequência, e a
  primeira tela é o ano de nascimento (parentGate) antes de mostrar o que o Premium tem. A ficha nova foi enviada e
  estava "em análise".
- **(RESOLVIDO: apps transferidos em 16/12) Google Play — conta em risco:** a conta "Candeia Tecs" e todos os apps saem do Play em 28/12/2026 se a
  forma de pagamento não for verificada. Há também um "problema urgente" no perfil de pagamentos (aviso de 30/11) e a
  declaração de status de comerciante (prazo 01/02/2027). Só o Solano pode resolver (dados de pagamento).
- **Ficha do Google Play:** descrição completa reescrita em 06/12. Está em "Visão geral da publicação" como 1 mudança
  pronta, mas o envio para revisão parou no aviso "Declaração incompleta de status de comerciante". Falta o Solano
  preencher a declaração (ou clicar em "Continuar mesmo assim" → "Ignorar problema") e enviar. Texto em `marketing/loja/ficha_google_play.md`: grátis = tabuadas 2 e 3 nas 4 operações
  (desde a 1.0.30); Premium = 4 a 10, 180 criaturas. Saíram "1 a 5 grátis", "sem anúncios" como vantagem paga e "sem compras surpresa".
- **Versão no Play:** produção está na 1.0.28 (já com Billing 8.0.0). O aviso "Billing < 8" do Console deve vir de
  uma versão antiga em outra faixa. Falta enviar a 1.0.29 (.aab gerado no PC); usar o "O que há de novo" do mesmo arquivo.
- **Revisão da Apple (Guideline 2.1):** a resposta está pronta em `marketing/appstore/resposta_revisao_2_1.md`; falta
  o vídeo, a conta de demonstração e reenviar (ver "Situação da revisão"). Conferir no App Store Connect se mudou algo.
- **Contato:** site e política de privacidade com `contato@candeiatec.com.br` desde 19/11 (saiu o e-mail pessoal).
- **Ícone:** o da capa do WhatsApp da Candeia Tec é o `AppIcon-512@2x.png` do iOS (o Android tem moldura interna).
- **Google Play:** envio automático pelo workflow `android-play` (pronto; chave nova vale a partir de 11/12 20:13).
- **Plano de marketing 2027:** PDF guardado no Hub (Candeia_Tec › Marketing), não neste repositório.
