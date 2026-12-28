---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "CDC - Agregado de Gênero"
aula: 10
titulo: "Injeções de dependências do Delete Genre Message Handler"
duracao: "02:36"
status: transcrita
conteudo_id: 12265
video_id: "16429c0e-4db0-4a1b-9ebc-b4b9c8c93883"
temas: []
---

# Injeções de dependências do Delete Genre Message Handler

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [CDC - Agregado de Gênero](f337-m13-cdc-agregado-de-genero.md)

← [Implementação do Delete Genre Message Handler](../m13-cdc-agregado-de-genero/f337-m13-a09-implementacao-do-delete-genre-message-handler.md) · [Adicionando autenticação ao AdminCatalogClient Parte 1](../m13-cdc-agregado-de-genero/f337-m13-a11-adicionando-autenticacao-ao-admincatalogclient.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso. E, bom, continuando o assunto da aula anterior, nós faremos o registro de todas as dependências para que o Delete Genuine Message Handler funcione corretamente. Então, nós iremos trabalhar aqui dentro de Service Registration, Extensions, alterando aqui o nosso Add Consumers. Por enquanto, nós temos o Kafka Consumer para o Genuine Payload Model, utilizando o Save Genuine Message Handler como sendo um Message Handler default. Agora, nós teremos algo muito semelhante com o que nós temos aqui para a categoria. Então, eu, inclusive, vou copiar aqui todas essas linhas de código, tá? A partir do With Save Category Message Handler e vou colar aqui embaixo do With Default. Então, deixa eu ajustar a indentação. Aqui eu tenho um registro duplicado.

**[00:48]** E agora eu vou substituir o With Default só por With, porque agora nós temos uma condição para que esse Message Handler seja invocado. E nós teremos também aqui um Delete Genuine Message Handler para quando a operação for uma operação de Delete e, por fim, nós registramos todos os serviços. É claro que nós não podemos nos esquecer de registrar o Message Handler propriamente dito, tá? Lembrando, para que o nosso consumidor genérico funcione, aqui nessa linha, vamos verificar aqui na linha 86, né? Onde nós obtemos o Message Handler Type e, em seguida, com esse Type, nós fazemos um Get Required Service. Para que isso funcione, deixa eu voltar aqui, aqui na linha 97, né?

**[01:33]** Nós obtemos o Handler a partir desse Type, passando aqui o Type para o nosso Service Provider. Para que isso funcione, é preciso que esse serviço, esse Message Handler, tenha sido configurado, tenha sido injetado. Então, nós vamos injetar ele aqui agora. Nós temos o Save Genuine Message Handler e nós precisamos do Delete Genuine Message Handler. E agora, tudo deve funcionar. Eu já estou aqui com os containers necessários para os testes rodando na minha máquina. Então, nós vamos aqui navegar até os nossos testes. Opa, melhor aqui, testes. Vamos procurar os testes Entry Range, vamos até Consumers e vamos rodar todos os testes relacionados a Genuine. Nós precisamos, claro, esperar que a aplicação compile, suba e assim por diante.

**[02:21]** Então, eu vou interromper a gravação da aula e eu volto quando os testes forem executados. E aqui está, todos os testes foram executados com sucesso. Portanto, o nosso Delete Genuine já está funcionando. Mais uma vez, eu espero que você tenha gostado e nós nos vemos na nossa próxima aula.

---

← [Implementação do Delete Genre Message Handler](../m13-cdc-agregado-de-genero/f337-m13-a09-implementacao-do-delete-genre-message-handler.md) · [Adicionando autenticação ao AdminCatalogClient Parte 1](../m13-cdc-agregado-de-genero/f337-m13-a11-adicionando-autenticacao-ao-admincatalogclient.md) →
