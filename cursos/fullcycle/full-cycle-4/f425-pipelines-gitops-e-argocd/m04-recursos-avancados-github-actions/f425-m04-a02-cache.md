---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Pipelines, GitOps e ArgoCD"
modulo: "Recursos Avançados Github Actions"
aula: 2
titulo: "Cache"
duracao: "07:26"
status: transcrita
conteudo_id: 18952
video_id: "23266abb-515d-4d8a-b1d9-5b2ab74a82f7"
temas: []
---

# Cache

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Pipelines, GitOps e ArgoCD](../f425-pipelines-gitops-e-argocd.md) › [Recursos Avançados Github Actions](f425-m04-recursos-avancados-github-actions.md)

← [Secrets](../m04-recursos-avancados-github-actions/f425-m04-a01-secrets.md) · [Matriz](../m04-recursos-avancados-github-actions/f425-m04-a03-matriz.md) →

## Transcrição

**[00:00]** E agora a gente vai falar sobre os dois tipos que nós temos para ativar os nossos caches, que é o built-in e o manual. Aquele que a gente ativou no módulo passado, onde a gente foi lá na nossa linha, dentro do nosso step e ativou lá o nosso cache, é chamado de built-in. Esse é o nosso nível mais simples de ativar o cache dentro da nossa pipeline. Ele já é uma... pré-configuração que vem da nossa action, onde a gente apenas habilita o cache daquele step, daquela action. Ou seja, ele é focado apenas no padrão de cada linguagem. Ou seja, cada linguagem já vem como pré-configurada uma forma de gerenciar o cache daquele tipo de linguagem.

**[00:51]** Então, ele pega o caminho padrão de onde as dependências são instaladas. E cria ali o cache de uma forma padrão, de uma forma pré-configurada. Ou seja, ele carrega os principais componentes, carrega as dependências e fica sempre no mesmo arquivo. E fica sempre no mesmo diretório padrão que foi pré-configurado dentro do nosso step. Isso é mais simples de ser feito, é mais simples de aplicar na nossa pipeline, mas... a gente não tem muito controle do que acontece. Então, se a gente precisar salvar em uma outra pasta, se a gente precisar otimizar esse cache ou trabalhar de qualquer forma que a gente queira com os arquivos que estão sendo gravados, a gente não tem esse poder.

**[01:46]** Já na implementação do cache manual, a gente utiliza uma action que chama cache. E aí a gente tem o controle total de tudo aquilo que a gente quer salvar daquele step da nossa aplicação. Ou seja, a gente pode escolher os arquivos, a gente define a chave que vai ser gerada para identificar o nosso cache, porque esse é um ponto muito importante. Todo cache tem uma chave de identificação. Então, por exemplo, se a gente tem uma propriedade no nosso sistema que não é constantemente atualizada, e a gente quer utilizar o cache, para aquela informação específica, a gente pode definir um range de datas. Então, para aquele tipo de informação que está no cache, a gente cria uma chave.

**[02:39]** E toda vez que o cache bater naquela chave, ele vai retornar os mesmos valores. Por exemplo, depois que acontece o sorteio da Mega Sena, são sempre os mesmos números que milhares de pessoas vão consultar. A gente pode criar um hash, uma chave específica para consultar esses números. Então, por exemplo, jogo de 2026, número 37. A gente cria uma chave com essas informações e todo mundo que acessar o sistema da Loteria Federal para consultar os números da Mega Sena daquele jogo específico, sempre vão retornar a mesma informação. Em vez dessa informação ser salva no banco de dados, ele vai pegar e vai poder retornar de uma camada de cache.

**[03:28]** E como são milhares de pessoas acessando, Vou usar a mesma chave, o mesmo caminho para acessar essa informação. Então, a gente pode deixar disponível em cache. E aí, aqui no nosso cache manual, a gente pode gerenciar essas informações. Então, a partir da chave que a gente definiu e do path de onde estão salvas as informações, a gente pode devolver para o usuário. Essa é a principal diferença entre esses dois modelos. Um é totalmente simples, totalmente automatizado, mas a gente não tem nenhum controle sobre as informações que estão salvas e nem o local onde a informação é salva. Já o outro é como um step mesmo, então a gente pode configurar através dos parâmetros que a gente passa, as chaves, o caminho, a gente pode colocar dois diretórios para salvar duas partes de cache.

**[04:24]** Então a gente tem uma autonomia maior. Bom, e aqui como funciona o nosso Actions Cache? E aqui passando um pouquinho de campo a campo. A gente tem o path, ou seja, é o que a gente vai guardar. A gente tem aqui a propriedade key, que é a informação do POM. Então ele gera um hash. E toda vez que muda esse nosso POM, ele altera a chave. E quando a chave é alterada, o cache é atualizado. Ou seja, enquanto essa chave não for modificada, não há necessidade de atualizar o cache.

**[05:17]** Bom, a próxima propriedade é RESTORE KEYS, ou seja, é o plano B. Se aqui é o principal componente que a gente tem, a principal chave, o identificador, que garante que aquele conteúdo, quando dá matching com aquele conteúdo, eu não preciso executar aquele step, porque eu vou recuperar as minhas informações do meu cache, o Restore Keys é o que permite que a gente possa trazer um cache parcial, ou seja, se parte da nossa chave que a gente está consultando bate com as informações do Restore Key, então ele pega as informações dali, e baixa só aquilo que ele ainda não tem. Ou seja, é um cache parcial por prefixo. Então, no nosso exemplo aqui, tudo que está como Maven aqui, tem essa propriedade runnerOS Maven, ele vai utilizar como base da chave.

**[06:15]** E se ele encontrar algum conteúdo a partir disso, ele usa como a base do nosso cache. Ou seja, esse restore keys serve para a gente criar uma base, para a gente criar o conteúdo no nosso cache. E o restore keys tem o propósito de ser um pontapé inicial, ou seja, ele pode ter uma porcentagem daquilo que a gente precisa baixar. Em vez de a gente carregar todas as dependências, ele já tem uma porcentagem lá pré-carregada, que foi feita anteriormente, e inicia a partir do que... Então ele tem uma parte daquilo que a gente deseja. E inicia a partir do que ele já tem para concluir até a gente carregar tudo que a gente precisa aqui.

**[07:06]** Nossas dependências para serem armazenadas no cache. E o output cache hit igual a true é que no acerto exato, então, se ele encontrou uma chave com aquela informação, então ele dá um skip daquele passo.

---

← [Secrets](../m04-recursos-avancados-github-actions/f425-m04-a01-secrets.md) · [Matriz](../m04-recursos-avancados-github-actions/f425-m04-a03-matriz.md) →
