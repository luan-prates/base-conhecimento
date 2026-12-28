---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Use cases vídeo"
aula: 11
titulo: "Injetar as interfaces dos repositórios no caso de uso de criação de video"
duracao: "06:50"
status: transcrita
conteudo_id: 8540
video_id: "4344f492-25a8-4a16-a160-0ed57c04afd3"
temas: []
---

# Injetar as interfaces dos repositórios no caso de uso de criação de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Use cases vídeo](f338-m23-use-cases-video.md)

← [Mudar as interfaces dos repositórios de genres e castmenbers](../m23-use-cases-video/f338-m23-a10-mudar-as-interfaces-dos-repositorios-de-genres-e.md) · [Validar ids no caso de uso](../m23-use-cases-video/f338-m23-a12-validar-ids-no-caso-de-uso.md) →

## Transcrição

**[00:00]** Continuando, o que a gente tem que fazer agora? Agora a gente já está com 3 interfaces, que é justamente para nós validar os IDs depois. Então, aqui no nosso teste, a gente faz um teste, essa implementação, a gente já tem aqui um método que define como o construtor tem que ser, e aqui, então, nós vamos passar os outros 3 repositórios que a gente precisa. A gente está passando apenas o repositório, que eu vou chamar de repositório, simples mesmo, que é o repositório do vídeo, mas vamos usar também o repositório categoria, de vídeo, de vídeo, não, de genre, e castmember, justamente para nos validar que os IDs que eu recebi do meu editor de entrada realmente existem no banco, porque assim eu garanto que eu crio as nossas entidades de vídeo com dados reais, com dados realmente que eu posso depois persistir no banco, isso é um ponto bem importante. Então, eu vou falar aqui, eu vou receber um outro parâmetro, vou deixar até uma linha de baixo só para dar uma diferenciada, um repositório, só que não vai chamar simplesmente repositório, a gente já tem esse parâmetro em cima, só que eu vou deixar bem claro, repositório de categoria.

**[00:56]** Eu vou mockar esse cara, aqui eu vou ter o nosso create, mock, repositório, categoria, perfeito. Se eu rodar aqui, obviamente vai falhar, porque não existe esse cara, vamos, primeiramente, implementar aqui, esse nosso método, obviamente, esse editor que eu copiei aqui, o nosso create, mock, repositório, que eu escolhi repositório de vídeo, e aqui eu vou criar o nosso repositório de categoria. Então, eu pego esse declare, e aqui eu pego o nosso categor, repositório, interface, importar esse cara, e o que que eu vou utilizar nele?

**[01:46]** Basicamente, o método getIdsBy, vou pegar aqui o nome do método certinho, pra não ter erro, e vou mockar esse método aqui, que é o que eu preciso. Perfeito. E ele vai retornar aqui um array com os ids, return, agora vai retornar vazio, eu vou receber esses ids aqui, porque vai ficar mais fácil a gente fazer esse teste, apesar que eu acabei de trabalhar com o DataProvider também, mas, tranquilos, vai receber aqui o nosso array, com categories, e o response. Daí a gente consegue testar vários cenários. Perfeito?

**[02:48]** Agora a gente vai entrar no nosso UseCase, e injetar essa interface, com o nome do parâmetro repositório, category, vamos ver aqui agora, protected, aqui agora eu vou injetar o nosso category, repositório, interface, com o nome de categoria, com o nome de category, repositório, categoria. Perfeito? Vou importar aqui o sum, salvo aqui, salvo aqui o teste novo, aqui já dá dano, porque a gente está passando de novo, estou querendo ver o nosso UseCase de novo, mas não passa a nossa interface.

**[03:48]** Bota aqui, e passou. Já vamos fazer para os outros também, os outros aqui por enquanto a gente pode simplesmente copiar aqui, este cara, agora vai ser um mock category, vai ser um mock de general, vai receber o general's id, mod general's response, id's, aqui a gente pega o nosso general, repositório interface, e aqui o cast members, perfeito?

**[04:54]** Neste import aqui é só deixar um calinha, esse vídeo aqui também, eu vou passar agora o nosso general, beleza, e que eu passo o nosso cast member, cast member, e como a gente está repetindo este código aqui, isto que não está legal, depois a gente pode colocar isto aqui, olhando no construtor, justamente ele será para não repetir isto aqui, aqui também.

**[06:00]** O radar obviamente vai falhar, porque a gente não tem estes dois parâmetros rotativos ainda, então vamos criar o nosso repositório interface, aqui eu vou injetar o nosso general, repositório interface, tem que importar esta interface, e o cast member, repositório interface, tem que importar esta interface, e o cast member, vamos ver se também tem os membros de elenco, ok, bota aqui agora, boto e passou, maravilha, deixe-me rodar todos os testes neste arquivo, ctrl alt L, rodei todos os testes, ctrl alt F, e está passando tudo certinho.

---

← [Mudar as interfaces dos repositórios de genres e castmenbers](../m23-use-cases-video/f338-m23-a10-mudar-as-interfaces-dos-repositorios-de-genres-e.md) · [Validar ids no caso de uso](../m23-use-cases-video/f338-m23-a12-validar-ids-no-caso-de-uso.md) →
