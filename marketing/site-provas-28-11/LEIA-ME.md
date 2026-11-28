# Provas sociais novas para o site (preparado em 28/11, ESPERANDO O OK DO GABRIEL)

Pedido da Natália: colocar no site os vídeos de prova social feitos depois de 11/11.
Pelas regras da casa (CLAUDE.md), precisa do "pode" do dono: os arquivos entram no código do site
(`public/provas/`, via PR no repositório `leilonozap`) e a lista é uma linha nova no banco (`provas_sociais`).

## Arquivos (mesmo padrão das provas que já estão no ar: full 540x960, prev 360x640 6s mudo, poster webp)
| arquivo | o que é |
|---|---|
| elisama-iphone18-* | Já encontrou o dono EP.03, iPhone 18 Pro Max R$ 7.750 (11/11). Cartão final "sábado PCX" cortado. |
| presente-filha-* | Já encontrou o dono EP.04, iPhone que virou presente da filha. Final é genérico. |
| iphones-ja-tem-dono-* | Compilação "esses já têm dono", versão SEM a abertura "HOJE 20h" e sem o cartão final. |

## Migração sugerida (só conteúdo; rodar de novo não duplica)
```sql
-- Provas sociais novas (28/11/2026): EP.03 (iPhone 18 Pro Max), EP.04 (presente da filha) e a compilação "já têm dono".
insert into public.provas_sociais (id, auction_id, ordem, ativo, tipo, quem, produto, valor, legenda, poster, preview, video, quando) values
 ('prova_elisama_iphone18', 'aed8c25bf2eeaefee18bbd5b', -4, true, 'arremate', 'Murilo H.', 'iPhone 18 Pro Max 256GB', 7750, null,
  '/provas/elisama-iphone18-poster.webp', '/provas/elisama-iphone18-prev.mp4', '/provas/elisama-iphone18-full.mp4', '2026-11-11 23:17:58+00'),
 ('prova_iphones_ja_tem_dono', null, -3, true, 'depoimento', 'Clientes Leilão NoZap', null, 0, 'Esses iPhones já têm dono 💚',
  '/provas/iphones-ja-tem-dono-poster.webp', '/provas/iphones-ja-tem-dono-prev.mp4', '/provas/iphones-ja-tem-dono-full.mp4', '2026-11-28 12:00:00+00'),
 ('prova_presente_filha', null, -2, true, 'depoimento', 'Cliente Leilão NoZap', null, 0, 'Virou presente da filha 💚',
  '/provas/presente-filha-poster.webp', '/provas/presente-filha-prev.mp4', '/provas/presente-filha-full.mp4', '2026-11-23 12:00:00+00')
on conflict (id) do nothing;
```
O EP.04 entra como "depoimento" (sem produto e valor) porque não confirmei no sistema qual leilão é o dele.
