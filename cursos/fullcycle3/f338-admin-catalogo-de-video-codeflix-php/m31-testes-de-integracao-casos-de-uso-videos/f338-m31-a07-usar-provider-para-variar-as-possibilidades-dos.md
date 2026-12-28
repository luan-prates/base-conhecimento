---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Testes de integração casos de uso vídeos"
aula: 7
titulo: "Usar provider para variar as possibilidades dos testes com arquivos"
duracao: "06:05"
status: transcrita
conteudo_id: 9000
video_id: "56689dbe-8600-4d8c-8646-765f8b9e2a6d"
temas: []
---

# Usar provider para variar as possibilidades dos testes com arquivos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Testes de integração casos de uso vídeos](f338-m31-testes-de-integracao-casos-de-uso-videos.md)

← [Usar provider para variar as possibilidades dos testes](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a06-usar-provider-para-variar-as-possibilidades-dos.md) · [Criar stub para upload de vídeos](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a08-criar-stub-para-upload-de-videos.md) →

## Transcrição

**[00:00]** Então, agora o que a gente vai fazer? Nós vamos criar uma possibilidade onde nós vamos poder passar ou não os arquivos. E com isso, então, a gente vai utilizar Provider para justamente garantir essas variações de possibilidades. A gente já entendeu bem a dinâmica aqui de Provider. Então, eu vou criar as novas entradas. Vai ser um tipo boolean. Para dizer que vai ter vídeo. Se for ter vídeo, a gente cria a mídia de vídeo e passa ele e testa para verificar se está tudo certo ou não. Eu vou chamar aqui de ReefMediaVideo. Checa o valor de footfalse, fazer o mesmo para todos. Nós temos outro boolean chamado Reeftrailer, também falso. Um outro Reeftump, também falso. Um outro ThumbHalf. E o último Banner. Um boolean e um Banner. Perfeito. Agora a gente vai testar todas as possibilidades.

**[00:55]** E vamos criar aqui. Vou copiar aqui para não perder a referência. Então, eu vou vir aqui no meu Provider e agora no Provider eu passo outras informações. Vou dar um CTRL D nesse boolean aqui. Perfeito. Então, agora que eu vou mudar as variações. Então, mídia e vídeo. Eu vou passar o ThumbHalf. Apenas este. Aí já vou mudar a descrição também. Estou passando todos os ID's. Mídia. Vídeo. No segundo, eu não preciso passar esses valores que vai assumir o valor de footfalse. Então, o que eu vou deixar? ReefFault. ReefFaultFiles.

**[01:55]** Em arquivos. Nosso segundo teste é aqui. A gente vai testar todas essas dinâmicas agora. Agora eu vou utilizar esses valores. Então, veja que quando eu quiser passar vídeo o valor vai ser TRUE. Então, aqui eu só vou colocar o File. Eu vou criar o File da mesma forma. Tanto faz o tipo de arquivo que eu estou passando. Se for imagem, vídeo, enfim. É um arquivo fake. Lembrando que depois quando eu criar esse ThumbName eu preciso passar isso mais. Então, eu vou verificar. Se nossa variável if vídeo for em 4u, retorna o arquivo que tem o provisório upload. Caso contrário, o valor de footfalse é NULL. Só isso e nada mais. Vou repetir esse mesmo processo para todos. No caso, agora eu vou passar aqui o Trailer. Vou passar o Banner. Vou passar o Thumb.

**[02:56]** E eu vou passar o ThumbHalf. Uma das variáveis. Então, aqui nós temos a variável Trailer. E o Trailer. Nós temos o Banner. Nós temos o Thumb. Perfeito? Então, veja se eu passo os valores vaideiros aqui. E agora o que é que muda? Nas verificações eu não posso simplesmente agora utilizar certo NULL. Porque não duda. Porque vai mudar de acordo com o valor da variável. Às vezes pode ser NULL, às vezes pode não ser. Então, eu vou fazer um AssetEquals, deixa eu ver se o parque vai me ajudar.

**[03:43]** AssetEquals. Não ajudou. Qual que vai ser a condição? Na verdade, eu vou fazer um AssetTrue. Vai ser mais fácil. AssetTrue. Ele nunca vai retornar True, mas ele só vai retornar True se o valor for igual a NULL. Vamos pensar aqui. Se informar o Banner. Não o Banner, no caso, o MediaVideo. Se informar ele, o nosso response da vídeo tem que ser diferente de NULL. Caso contrário, tem que ser igual a NULL. Deixa eu ver aqui. A página completou. Então, se informar, se esse valor for igual a True, isso aqui tem que ser diferente de NULL.

**[04:29]** Caso contrário, esse response vídeo tem que ser igual a NULL. Perfeito, então é isso. Então, se informou a mídia, tem que ser diferente de NULL. Caso não informou, tem que ser igual a NULL. E eu vou repetir o mesmo para todos. Deixa eu ver se isso vai me ajudar a completar aqui agora. Trailer. Se eu tiver vontade de ocupar, acho que eu tenho inteligência artificial aqui. Muitas vezes a gente usa o Programação com Tab, isso ajuda bastante. E é isso. A gente comparou nossos 5 mídias aqui. Vamos testar? Hora da verdade. Cruzo os dedinhos e... muro Alt F e passou de primeira. Maravilha. Agora, a gente pode testar N possibilidades. Então, eu vou vir aqui. Vou criar uma nova possibilidade. Então, eu vou passar todos os IDs. Vou passar apenas com 2, só para mudar aqui também.

**[05:17]** E... ao mídias, todas as mídias. Vou passar TRUE para todos. Você percebe que eu estou passando uma nova condição, ou seja, passando TRUE para todos. Continuar passando da mesma forma. E aqui, agora, a gente pode testar várias possibilidades. Por exemplo, agora eu quero passar com 100 IDs. E... ao mídias. Outra possibilidade. Então, eu passo 0, 0, 0 e TRUE, TRUE, TRUE. Volto aqui de novo, aumento a quantidade de exceções e continua funcionando. Então, veja que a nossa dinâmica funcionou e funcionou muito bem.

**[06:02]** Então, é isso aí e bora para a nossa próxima aula.

---

← [Usar provider para variar as possibilidades dos testes](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a06-usar-provider-para-variar-as-possibilidades-dos.md) · [Criar stub para upload de vídeos](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a08-criar-stub-para-upload-de-videos.md) →
