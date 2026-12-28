---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Repositório de vídeo"
aula: 14
titulo: "Teste de integração atualizar vídeo e sincronizar ids"
duracao: "03:42"
status: transcrita
conteudo_id: 8844
video_id: "9fa79ff6-f43d-4e0b-95a5-366df1b85bb0"
temas: []
---

# Teste de integração atualizar vídeo e sincronizar ids

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Repositório de vídeo](f338-m28-repositorio-de-video.md)

← [Teste de integração atualizar video](../m28-repositorio-de-video/f338-m28-a13-teste-de-integracao-atualizar-video.md) · [Teste de integração deletar video not found exception](../m28-repositorio-de-video/f338-m28-a15-teste-de-integracao-deletar-video-not-found.md) →

## Transcrição

**[00:00]** Algo que a gente não pode esquecer aqui no nosso teste, não só no teste, mas na implementação em si do update, é de sincronizar também as categorias, genders e castmembers, membros do elenco. Então o que a gente tem que fazer para fazer isso, ou seja, resolver esse caso? A gente já isolamos aqui o método SYNC relationships, isso que já ajuda bastante a gente. Onde ele já vai fazer o SYNC, isso é ótimo, porque o contrato da API com o front-end garante que, no momento de atualizar, a gente vai receber também esses IDs, já os IDs atualizados. Então isso facilita para a gente simplesmente utilizar o SYNC e pronto, acabou. No back-end fica muito mais fácil. Então aqui, eu atualizo a nossa entidade, beleza? E neste momento aqui, eu vou chamar o nosso SYNC relationships, passando o nosso model, passando o nosso entity DB, e eu passo o nosso entity.

**[01:00]** Eu posso até depois do refresh, que já vai ter os dados atualizados. Beleza? Então eu já fiz isso agora, ou seja, no model, no repositório, já está ok. E agora o que a gente tem que fazer são os testes. Então como que a gente pode fazer os testes? Deixa eu copiar aqui do nosso CREATE, que facilita para a gente, vou copiar aqui essa parte. SYNC nosso update, depois a gente pensa em PROVIDERS, a gente refatora esse teste aqui, mas por ora vamos simplesmente fazer isso. Então seria quatro categorias, quatro gêneros, quatro castmembers, perfeito? E agora eu vou adicionar esses valores na nossa entidade, para verificar se realmente vai sincronizar ou não. Aqui eu só vou colocar valores diferentes, vou colocar 10.

**[01:48]** Perfeito? Vou botar aqui o nosso CREATE, CREATE, INSERT, vou sincronizar, vou sincronizar aqui na entidade, antes de mandar cadastrar, vou adicionar esses valores na entidade, para estar com os valores atualizados. E depois a gente faz aquela inserção, que pode ser essa daqui. Aqui a gente faz essa verificação também. Ok? Então estou verificando os IDs, e perfeito. É a mesma verificação, mas que vai dar uma segurança para a gente muito grande, porque aí eu estou garantindo a consistência dos dados, o que foi persistir no banco, para verificar se realmente sincronizou, se os dados realmente estão no banco, então tudo isso.

**[02:42]** Inclusive aqui, esse aqui também é interessante de fazer, verificar se os dados nas tabelas PIVOS estão coerentes também, nessas mesmas inserções, aqui no caso a quantidade é 10. Eu podia até fazer aqui um COUNT, que ficaria dinâmico, mas está tranquilo, depois a gente for trabalhar com a Provider, está fácil. Modo teste aqui, e passou de primeira. Maravilha, porém agora a gente está garantindo também, toda a questão de consistência, se por exemplo, eu mandei 10 categorias com um vídeo, então a gente está garantindo que esses valores realmente foram sincronizados no banco, se a gente tinha 10, agora tem apenas os 10 que passou, os 10 novos, ou se a gente tinha 20, agora tem apenas 10, a gente garantiu isso, e tem mais que a gente fez, a gente validou se os valores realmente que retornou, ou seja, consistência dos dados retornados também está ok, então a gente fez uma cobertura bem feitinha desse caso aqui, isso é muito importante, e feito.

**[03:39]** É isso aí, e bora para o nosso próximo teste.

---

← [Teste de integração atualizar video](../m28-repositorio-de-video/f338-m28-a13-teste-de-integracao-atualizar-video.md) · [Teste de integração deletar video not found exception](../m28-repositorio-de-video/f338-m28-a15-teste-de-integracao-deletar-video-not-found.md) →
