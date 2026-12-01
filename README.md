# Plugins do Claude da Cômodo

> **Quer fazer vídeos do Daniel? Abra o [COMECE-AQUI.md](COMECE-AQUI.md)**: um texto para colar no Claude e o seu primeiro vídeo de teste, sem precisar saber programar.

Marketplace privado com os plugins de vídeo da Cômodo:

- **video-daniel-comodo**: vídeos com o clone de IA do Daniel, vertical ou horizontal, em 4 estilos (A padrão Cômodo, B cartões de vidro, C tela dividida, D motion art sem HeyGen); voz na ElevenLabs, vídeo na HeyGen, ajustes pedidos no ClickUp. Veja `video-daniel-comodo/LEIA-ME.md`.
- **editor-videos-comodo**: edição no padrão do time (reels/ADS CMDxxx, legenda padrão, zooms, motions, LUT) e decupagem com cortes suaves para o Premiere. Veja `editor-videos-comodo/LEIA-ME.md`.
- **validador-videos-comodo**: validador crítico que escreve o laudo GRAVE/MÉDIO/LEVE antes da entrega. Veja `validador-videos-comodo/LEIA-ME.md`.

## Adicionar no Claude
No app Claude: Personalização → Plugins → Adicionar → marketplace → `jccomodo/comodo-plugins`. Depois instale os plugins que for usar (`video-daniel-comodo`, `editor-videos-comodo`, `validador-videos-comodo`).
No terminal `claude`:
```
/plugin marketplace add jccomodo/comodo-plugins
/plugin install video-daniel-comodo@comodo
/plugin install editor-videos-comodo@comodo
/plugin install validador-videos-comodo@comodo
```
Repositório público: qualquer pessoa da Cômodo adiciona sem convite. As chaves (ElevenLabs, HeyGen) não ficam aqui; cada pessoa cola no próprio `.env`.
