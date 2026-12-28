---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Comunicação entre sistemas"
modulo: "gRPC"
aula: 9
titulo: "Fazendo setup do projeto"
duracao: "02:23"
status: transcrita
conteudo_id: 9939
video_id: "0d37be23-8933-4057-9ef6-5b87574559f8"
temas: []
---

# Fazendo setup do projeto

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Comunicação entre sistemas](../f316-comunicacao-entre-sistemas.md) › [gRPC](f316-m05-grpc.md)

← [Instalando compilador e plugins](../m05-grpc/f316-m05-a08-instalando-compilador-e-plugins.md) · [Criando nosso protofile](../m05-grpc/f316-m05-a10-criando-nosso-protofile.md) →

## Transcrição

**[00:00]** Bom pessoal, agora que nós já temos o plugin, o compilador do protoc e tudo mais, o que que a gente vai fazer? Nós vamos iniciar, inicializar o nosso projeto com o Go. Então eu vou dar um go mod init, vou colocar aqui essa url, que vai ser o repositório onde a gente pode baixar esse camarada aqui, legal? Como nós já estávamos trabalhando recentemente com o GraphQL, nós temos aqui alguma coisa interna que vai nos ajudar, legal? Eu vou criar aqui uma pastinha chamada internal, tá difícil hein, internal, e dentro do internal o que que eu vou colocar aqui pra gente, galera?

**[00:54]** Então vou copiar a nossa pasta database, que tinha o category e o course, que a gente já tinha feito, vou copiar aqui também somente isso, somente o database tá de boas aqui pra gente, beleza? Então com isso a gente já consegue falar com banco de dados e coisas do tipo, tá? Somente pra gente não perder tempo com persistência de dados ou coisas desse tipo, beleza? Agora eu vou chegar aqui, vou dar um go mod tidy, e agora ele vai baixar as nossas dependências. Com isso aqui, nós já temos um projeto funcional com o Go, onde a gente tem a nossa categoria e o curso, exatamente como a gente tem ali na parte do GraphQL, legal?

**[01:42]** Simplesmente copiei essa pastinha aqui pra gente não perder tempo, legal? Se nós já temos essa estrutura do nosso projeto funcionando e tudo mais, o que que nós vamos fazer? Nós vamos começar a trabalhar com a definição do nosso protofile, tá? E essa definição do nosso protofile vai conseguir no final do dia gerar um esquema, um contrato pra que nós possamos utilizar gRPC com protocol buffers, beleza? A gente vai fazer isso no próximo vídeo aqui pra gente, vamos nessa!

---

← [Instalando compilador e plugins](../m05-grpc/f316-m05-a08-instalando-compilador-e-plugins.md) · [Criando nosso protofile](../m05-grpc/f316-m05-a10-criando-nosso-protofile.md) →
