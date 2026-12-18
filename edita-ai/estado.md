# Estado - Marcela Pilegi Terence (@materencelash)
- Cores: fundo #EEE1D7, texto marrom da maca #5A3524 (apoio caramelo #AA7769), destaque dourado #C48A3A, faixa salmão #D8A79C. NÃO usar rosa queimado/roxo #A32E71.
- Fontes manual (Walterosse/Beauty Queen/Aaaargh) indisponíveis -> Playfair Display (título/legenda) + Montserrat (texto).
- Estilo proposto: Elegante + Manchete + E-book + médio + zoom.
- Chamada: "Bora já chamar no WhatsApp pra não ficar sem horário!"
- Usa: queriiida, gata, depenada, capenga.

## v1 · Transição antes/depois brow lamination (2026-11-27)
- Vídeos sem fala, 4K 60fps SDR. Antes 2.0–4.5s, depois 0.2–3.6s. Total 5,9s.
- Gancho: "Sobrancelhas sem volume? / Olha *a diferença*" (escolhido por ela). Cartões claros, etiquetas ANTES/DEPOIS · Brow Lamination, chamada WhatsApp no fim.
- Transição zoom com desfoque + whoosh; pop no DEPOIS; ding na chamada. Sem trilha (ela coloca música do Instagram).
- Status: enviado, aguardando aprovação.
- Ela pediu transição MAIS LIMPA: sem texto no vídeo (gancho/chamada vão na legenda do Reels). Versão limpa enviada. Referência de transição: reel do Instagram (link não abre daqui) - pedido gravação de tela.
- Ela me chama de "Claudinho".
- Referência vista (gravação de tela): fusão suave (dissolve ~0,5s) com o rosto no mesmo lugar; texto mínimo branco fino ("Minha sobrancelha é fina e sem volume" -> "Resolvido!").
- Versão FUSÃO enviada: rostos alinhados pelos olhos, dissolve 0,5s, sem texto, sem efeito sonoro. 3,9s. Antes 2.0–4.17s, depois 1.33–3.57s.
- Pediu câmera lenta na troca (como na referência) + frase da referência com fonte/cores dela, sem atrapalhar a transição.
- Versão PISCADA EM CÂMERA LENTA enviada: troca no piscar (antes f60 229-235 <-> depois 176-182), rampa 1x->0,5x, fusão a 0,25x, depois em 0,5x. 3,4s.
  Texto embaixo sobre a blusa (y~1400-1470): "Minha sobrancelha é fina e sem volume" Playfair itálico off-white #EEE1D7 -> "Resolvido!" dourado claro #E8C689.
- APROVADO ("Ficou perito!!") em 2026-11-27: versão piscada em câmera lenta. Estilo "Transição antes e depois" = fusão no piscar + câmera lenta + frase discreta embaixo (off-white -> "Resolvido!" dourado), sem cartões, sem efeitos sonoros, sem chamada no vídeo (vai na legenda do Reels).

## Stories fim de ano (2026-11-27)
- 5 stories, ela não aparece. 1 vídeo animado (pergunta dezembro + olhinho desenhado), 2 foto manutenção com zoom lento + cartão, 3 imagem "como funciona" (3 checks), 4 calendário semana Natal/Ano Novo (AGUARDANDO dias/horários e ocupados), 5 vídeo CTA WhatsApp com seta para o link.
- Textos propostos enviados; ela não pediu mudança.
- Story 4 pronto: 21 (1 livre), 22 e 23 ESGOTADO (carimbo), 28 (2), 29 (3), 30 (1). Horários dela são variáveis -> "horários combinados pelo WhatsApp".
- Story 2: ela apontou que a foto é manutenção em andamento; frase precisa mudar. Opções enviadas (1 recomendada: "Repondo os fiozinhos… pra ninguém chegar capenga no Natal"). Escolhida a 1; story 2 refeito. Sequência de 5 stories completa.
- Story 2: ela pediu menos edição -> texto simples sem fundo, off-white com sombra leve, embaixo sobre luva/cabelo; sem som; só zoom lento.
- APROVADO ('amei!!'). Preferência: fotos/vídeos de bastidor e procedimento = pouca edição, texto simples sem fundo, longe do trabalho. Sequência de 5 stories finalizada.

## Post feed vale-cílios (2026-12-01)
- Inspirado em post de frase (outro perfil); refeito com identidade dela, "panela" -> "blusinha". 1080x1350, só texto, Playfair marrom/dourado, olhinho desenhado.
- CTA pequena adicionada: 'Manda pro seu amigo secreto 😉' (dourado, Montserrat 30).
- CTA trocada para 'Manda pro grupo do amigo secreto 😉' (ela notou que a pessoa não sabe quem é o amigo secreto).
- CTA final (ideia dela): 'Já manda pro seu grupinho 😉'.

## Cartão do brinde de fim de ano (2026-12-10)
- Brinde: porta-óculos + Trento. Frase: "Um novo ano pede um novo olhar". 10% OFF no 1º agendamento de janeiro. A6 300dpi + PDF A4 com 4 cartões.
- Pedidos dela: tirar 'Queriiida' (forçado), vale mais discreto (sem caixa, só linha fina + texto pequeno dourado), cartão HORIZONTAL. Feito: A6 deitado 2 colunas + PDF A4 deitada com 4.
- Validade adicionada: 'Válido até 31/01/2027.'
- Pediu menor: versão 10 x 7 cm (8 por A4). Arquivos cartao_brinde_10x7.png / _A4.pdf.

## Padrão de edição de fotos - pele (2026-12-14)
- Ela mandou 5 pares antes/depois (padrao_fotos/antes, padrao_fotos/depois_ref) como referência.
- REGRA: cílios e sobrancelhas NÃO MEXER (pixels originais; verificado diferença 0). Padrão é só da PELE: cor/preset padronizado, pele uniforme, tirar manchas/imperfeições, "boa iluminação".
- Alvo medido nas referências (pele, CIELAB): L~65, a~+10, b~+20 (pêssego quente).
- Script: padrao_pele.py (python3 padrao_pele.py entrada.jpg saida.jpg).
- v1 (pele alisada) REPROVADA: ela quer como as refs = bem NÍTIDA, poros visíveis, tom uniforme. Fios: pode deixar só um pouquinho mais nítidos (sem mudar formato/quantidade).
- v2: filtro guiado p/ tom uniforme + realce de poros (sem pontinhos brilhantes) + saída 1920 no lado maior + nitidez leve nos fios. Enviada, aguardando opinião.
- 2026-12-15: ela quer pele IGUAL às refs (textura/poros/brilho). Análise: pele das refs foi regenerada por app de IA (poros/sardas novos onde o original é borrado). Testados upscalers ONNX (nomos8k, clear_reality, real_esrgan_x2, lsdir) e textura sintética: não chegam perto. Perguntado qual app ela usa; proposta: ela passa pele no app, eu faço cor/fios originais/recorte. Fios: APROVADO o resultado v2 (pixels originais + nitidez leve).
- Ela usou o CHATGPT nas edições. Combinado (2026-12-15): pele = versão do ChatGPT; cílios/sobrancelhas/olhos = foto original (nitidez leve). Script combinar_pele_chatgpt.py (alinha SIFT + fluxo óptico, pele do ChatGPT encaixada na geometria real). Foto 1 pronta em padrao_fotos/final/1.jpg (941x1672). APROVADA ("por enquanto está ótimo") - fluxo padrão: ela manda original + versão do ChatGPT, eu combino; ajustes finos a cada foto.

## Fotos 18/12 (IMG_0512, IMG_0513) - edita-ai/fotos/2026-12-18/
- Ela mandou só as originais (sem versão do ChatGPT) -> apliquei padrao_pele.py (v2).
- Correção no padrão: retoque só no ROSTO (tatuagem do ombro estava sumindo) e só tira vermelhidão/espinha; pintas e sardas ficam (são da pessoa).
- Enviadas; avisado que com a versão do ChatGPT dá pra fazer a combinação aprovada.
- IMG_0512: ela mandou a versão do ChatGPT -> combinada (IMG_0512_final.jpg, 1672x941). ChatGPT tinha dado zoom/mudado o enquadramento; mantive o enquadramento ORIGINAL. Ajuste no script: cor da região dos olhos casada por ganho (antes ficava mancha cinza em volta dos olhos).
- 18/12: ela pediu contraste dos fios 'beeem pouquinho' -> opção --contraste-fios (teste 0.12) em IMG_0512_final_fios_contraste.jpg, aguardando opinião. Versão aprovada antes = sem contraste extra.
- 18/12: teste 3 níveis de contraste dos fios: 0 / 0.12 / 0.22 (comparar_0512_contraste_fios_3.jpg). Aguardando escolha.
- 18/12: ela não viu diferença entre os níveis e tem receio de modificar muito. Zoom 0/22/40/60% (comparar_0512_contraste_fios_niveis.jpg): mesmo 60% é sutil (cílios já quase pretos). Notado: cílios com tom azulado/verde-azulado da luz da foto original.
- 18/12 APROVADO por ela: contraste dos fios 'um pouquinho' (0.12) e TIRAR o azulado. Causa do azulado: fios acinzentados (ganho de cor clareava os fios + luz fria). Script agora: ganho só na pele, fios escuros sem cor -> preto levemente quente. Padrão default do combinar_pele_chatgpt.py. Final: IMG_0512_FINAL_v2.jpg
