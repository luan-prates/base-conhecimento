---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Pipelines, GitOps e ArgoCD"
modulo: "Recursos Avançados Github Actions"
aula: 3
titulo: "Matriz"
duracao: "10:55"
status: transcrita
conteudo_id: 18953
video_id: "71ca4b3c-1a7d-48c2-bb18-78c27fb247da"
temas: []
---

# Matriz

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Pipelines, GitOps e ArgoCD](../f425-pipelines-gitops-e-argocd.md) › [Recursos Avançados Github Actions](f425-m04-recursos-avancados-github-actions.md)

← [Cache](../m04-recursos-avancados-github-actions/f425-m04-a02-cache.md) · [Concorrência](../m04-recursos-avancados-github-actions/f425-m04-a04-concorrencia.md) →

## Transcrição

**[00:00]** Então, o próximo conceito que a gente vai aprender é o de otimização. E uma das formas que a gente tem para otimizar a nossa pipeline também é através da matriz. E a matriz dá a possibilidade para a gente fazer mais em menos tempo e também não desperdiçar execução. Ou seja, a matriz permite que a gente possa paralelizar as execuções. Então a gente consegue fazer várias combinações de uma vez só. E um exemplo que a gente pode fazer é que eu posso iniciar tanto um build da minha aplicação na versão Java 17, Java 21, Java 25, de acordo com os ambientes que eu posso ter lá na frente para fazer o deploy.

**[00:50]** Um outro ponto que a gente vai ter também a aprender é o concurrency, que é a capacidade... da nossa pipeline, cancelar um job obsoleto, que a gente vai falar um pouquinho mais pra frente. E essa parte dessa otimização vai permitir a gente validar mais cenários sem gastar mais tempo de processamento da pipeline, sem fazer a nossa pipeline estender muito. Bom, e quais os benefícios que a gente tem? Uma matriz é um job que tem várias combinações, que podem ser executadas em paralelo.

**[01:40]** E um exemplo clássico para a gente aqui é a nossa aplicação rodar em múltiplas versões do Java, para a gente testar a performance, otimização do código, onde a gente pode perceber se há alguma incompatibilidade de versões bem cedo dentro da nossa pipeline. E a gente pode até colocar algumas versões de Java nos possíveis servidores que a gente vai implantar. E também tem a propriedade fail fast, que quando a gente seta essa informação, ela não derruba a matriz toda de uma vez por conta de uma falha. Então, por exemplo, se a nossa aplicação roda na versão Java 21, ela com certeza vai dar um problema de build na versão do Java 17.

**[02:27]** Porém, com essa propriedade a gente garante que ela não quebre as outras execuções. E um ponto importante também é que cada... cada versão, cada combinação vai rodar de forma isolada ou independente, ou seja, independente. Então, ele chega no step, dispara os processos em paralelo e espera a resposta de cada um deles, onde se um dá problema, não afeta os outros dois que já estão rodando independentemente desse processo que falhou. Na nossa demo, a gente vai aplicar esse conceito. onde a gente vai criar uma lista de versões do Java. Vamos comparar o resultado dessa compilação, desse build, e vamos ver o conceito de fail fast isolando a falha quando a nossa aplicação não conseguir fazer o build na versão do Java 17.

**[03:28]** Esse vai ser um ponto interessante para a gente ver o poder da matriz, o poder que a gente tem. de paralelizar tarefas, paralelizar validações que a gente queira fazer dentro do nosso código. Dentro da nossa pipeline. E agora a gente vai para a nossa aplicação. Bom, agora que a gente entendeu a importância, né? Como as vantagens de utilizar a matriz dentro do nosso workflow para o nosso build, eu trouxe aqui dois exemplos para a gente entender como que a gente pode utilizar isso, os benefícios. O primeiro é aquele que a gente já comentou nos nossos slides.

**[04:20]** Então, a gente vai rodar diferentes versões aqui do nosso ambiente de execução para a nossa JDK, para a nossa aplicação Java, e uma delas vai falhar. E o que a gente vai notar de interessante é que quando a gente faz esse commit aqui, a gente vai ver que ele dispara três jobs diferentes. Ou seja, ele vai disparar uma execução para o Java 17, uma para o 21 e uma para o 25. A nossa app está configurada para rodar a partir do Java 21. Ou seja, o 21 e o 25 vão dar sucesso e o 17 vai falhar. Porém... Como a gente está passando essa propriedade fail fast false, essa execução aqui não vai impactar as outras duas. Ou seja, essa vai falhar e as outras duas vão acontecer com sucesso.

**[05:19]** E a próxima que a gente vai utilizar, a gente também pode utilizar esse conceito de matriz, não só para utilizar múltiplas versões do Java, como também a gente pode testar a execução do nosso pipeline em diferentes tipos de ambientes. No nosso caso aqui, a gente vai fazer ele rodar dentro do Ubuntu e dentro do Windows. E também ele vai rodar dois tipos de teste, dois tipos de build lá, né? O teste e o teste de integração. Então, ele vai iniciar quatro jobs lá de workflow, dois testes. Um de Windows e outro de Linux.

**[06:09]** E dois testes de integração. Um de Ubuntu e outro de Windows. E todos vão rodar aqui dentro do Java 21. E aqui ele está pegando o profile aqui. O Spring Profile que a gente está passando aqui em cima. Então, eu vou dar um git push. E aí a gente vai ver aqui nas nossas ações. Os builds rodando. Aqui, ó. Ele iniciou quatro builds aqui, um de teste para o Ubuntu, um de teste de integração também para o Ubuntu, um de teste para o Windows e outro de teste de integração para o Windows.

**[07:00]** E aqui, quando a gente olha os quatro jobs rodando, mesmo aqueles que falham aqui, que era esperado falhar, os outros dois vão executar com sucesso. Ou seja, a gente garante que se a gente quiser testar a nossa aplicação para fazer deploy em diferentes tipos de sistemas operacionais, a gente pode garantir aqui, através desse modo de build, através de matriz, quais ambientes ele pode falhar. A gente criar os ajustes e subir os ajustes necessários para garantir. Que a nossa pipeline consiga antecipar erros possíveis em diferentes sistemas operacionais.

**[07:53]** E aqui, na nossa execução da nossa matriz do Java version, a gente vê aqui que o teste no Java 17 falhou por conta que não é suportado. Esse é o benefício. Da gente poder utilizar essa funcionalidade nessa fita e do GitHub Actions de matriz, ou seja, a gente consegue validar aqui a performance que a gente poderia tratar se a gente tivesse utilizando diferentes versões do Java. Então, o mesmo arquivo aqui que a gente criou o mesmo arquivo que a gente criou para fazer aqui o nosso checkout do nosso código e fazer aqui o nosso build, fazer rodar através da nossa versão do Java. O mesmo código conseguiu executar em três diferentes cenários.

**[08:56]** E aqui, no nosso build da matriz, a gente conseguiu fazer um processo um pouco mais além, onde a gente colocou dois sistemas operacionais diferentes para poder trabalhar e validar se aquela execução, se ao gerar o nosso pacote, isso aqui teria dado sucesso. Isso aqui também é importante pra gente fazer, porque às vezes a gente pode fazer o build local em uma versão, a gente pode trabalhar no Windows, e quando vai gerar o pacote no Ubuntu, ele pode dar erro. Ou ao contrário, ele pode rodar bem no Ubuntu, como rodou, e falhar no Windows. Então, esse é um dos princípios.

**[09:42]** Essa é uma das principais vantagens quando a gente usa pipeline. A gente tem o poder de antecipar erros. Então, a partir desse recurso de matriz, a gente pode reaproveitar o mesmo job, o mesmo arquivo, o mesmo workflow para validar diferentes cenários. Então, isso ajuda a gente a antecipar possíveis erros. E a gente também consegue começar a garantir que o nosso software, que a entrega do nosso software, sempre vai chegar com a maior qualidade possível, com menos erros de ambiente, com menos erros de versão de Java, com testes validados. Essa é a importância e a vantagem de se utilizar esses recursos na construção das nossas pipelines.

**[10:31]** Bom, é isso aí, espero que tenham gostado. Essa foi a nossa demo, a gente vai encerrando por aqui esse conceito, e agora é treinar, é praticar, ir modificando, modificando os cenários, tentando com o Node, e explorar a partir da base que a gente aprendeu aqui. Até a próxima!

---

← [Cache](../m04-recursos-avancados-github-actions/f425-m04-a02-cache.md) · [Concorrência](../m04-recursos-avancados-github-actions/f425-m04-a04-concorrencia.md) →
