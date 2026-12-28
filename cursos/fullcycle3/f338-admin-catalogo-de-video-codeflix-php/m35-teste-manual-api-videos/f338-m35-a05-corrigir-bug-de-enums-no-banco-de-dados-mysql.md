---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Teste manual API videos"
aula: 5
titulo: "Corrigir bug de enums no banco de dados mysql"
duracao: "03:14"
status: transcrita
conteudo_id: 9329
video_id: "5d0cd3b4-ba7e-4cfb-8c4f-02fd6da63326"
temas: []
---

# Corrigir bug de enums no banco de dados mysql

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Teste manual API videos](f338-m35-teste-manual-api-videos.md)

← [Testando manualmente a criação de videos com midias](../m35-teste-manual-api-videos/f338-m35-a04-testando-manualmente-a-criacao-de-videos-com.md) · [Testar manualmente a api de atualizar videos](../m35-teste-manual-api-videos/f338-m35-a06-testar-manualmente-a-api-de-atualizar-videos.md) →

## Transcrição

**[00:00]** Então, na última aula eu mostrei que é justamente o problema, que ele está tentando inserir aqui o nosso MIDI status, e ele está tentando passar esse valor, embora um valor correto, o valor exatamente como tem que ser, ele está passando esse valor como inteiro, e o banco de dados mais clara aceita apenas o valor do tipo string, então ele entende o enum como string. Se eu vier aqui no nosso MIDI status, tá, que está no meu domínio, e mudar aqui para string, lembrando que isso é um erro gravíssimo, que eu não tenho que mudar o meu domínio para atender a minha camada de infra, isso que já vai resolver, pelo menos o nosso MIDI status. Você vai ver que agora ele vai dar um outro erro, mas já não é o erro mais do, da coluna MIDI status, então veja, agora é da coluna type, então veja, eu resolvi parte do problema, mas eu mudei o meu domínio para atender isso, então o que eu vou fazer, vou dar um ctrl z, não mexo no meu domínio de forma alguma, o meu domínio é o que ele é, minha aplicação se vira e atende o domínio, vou dar um ctrl z, vou vir aqui no nosso trait, que está no nosso repositório, que simplesmente ajuda ali o nosso repositório, e aqui ó, eu posso fazer um casting, simples assim, então passo aqui um, faço um casting, de todos, então faço aqui do nosso vídeo, aqui também tem que fazer o casting, onde mais tem que fazer o casting, beleza, agora a gente tem um outro erro que vai ser nos types, vou ver se os types aqui estão ok, mídia, vídeo, trailer, banner, perfeito, legal, então eu resolvi que agora o nosso trait, que é o nosso vídeo trait, está dentro aqui de, olha lá, está dentro de app, repositórios, eloquent, traits, elas justamente a gente utiliza no nosso vídeo

**[01:44]** eloquente repositorio, olha lá aqui, a gente está utilizando essa trait, e ela que foi responsável por toda a parte de alteração da mídia, vou mandar aqui agora, continua o nosso erro, só que é o erro de type, então veja que o nosso erro de mídia a gente resolveu, simplesmente fazendo um casting ali, solução simples, esse cara daqui, como ele vem assim mídia types, a gente vai olhar aqui o nosso mídia types, esse cara aqui ele vem do nosso camada de infra, esse aqui sim eu posso passar pra int, não tem problema, só que se eu mudar aqui, dependendo ele pode dar problema ali no nosso migrate, acho que não vai dar, mas enfim, então o que que eu vou fazer, faço um casting aqui também, tá tranquilo, perceba eu posso mudar meu enum, ou eu posso mudar aqui fazendo um casting, aí fica até o critério, como eu já mudei aqui, eu vou continuar essa mesma pegada, como a gente tem type, em qualquer lugar tem type aqui, isso serve pra image, pra tudo, eu faço um casting, pronto, fiz isso, resolveu o nosso problema, eu venho aqui agora, mando de novo, e vamos ver, perfeito, então veja que ele fez o upload do vídeo, eu passo o trailer, ele vai fazer o upload do trailer, da imagem, ou seja, da thumb, do banner, então tudo ele vai fazer o upload também certinho, e tá aqui o nosso vídeo, se você olhar lá na Google, na Google Cloud Storage, vai ver que ele tem esse arquivo aqui armazenado lá, e cadastrou perfeitamente o nosso vídeo agora com mídia, resolvendo os nossos bugs, então é isso aí, e bora pra nossa próxima aula.

---

← [Testando manualmente a criação de videos com midias](../m35-teste-manual-api-videos/f338-m35-a04-testando-manualmente-a-criacao-de-videos-com.md) · [Testar manualmente a api de atualizar videos](../m35-teste-manual-api-videos/f338-m35-a06-testar-manualmente-a-api-de-atualizar-videos.md) →
