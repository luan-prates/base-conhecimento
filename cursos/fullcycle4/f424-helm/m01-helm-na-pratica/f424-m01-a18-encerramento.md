---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Helm"
modulo: "Helm na Prática"
aula: 18
titulo: "Encerramento"
duracao: "05:30"
status: transcrita
conteudo_id: 19113
video_id: "76e7c96c-579b-49f7-9955-c88e8f83ca58"
temas: []
---

# Encerramento

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Helm](../f424-helm.md) › [Helm na Prática](f424-m01-helm-na-pratica.md)

← [Otimizando Template com Arquivo Values Yaml](../m01-helm-na-pratica/f424-m01-a17-otimizando-template-com-arquivo-values-yaml.md)

## Transcrição

**[00:01]** Fala pessoal, tudo bem? Chegamos ao final da nossa jornada aqui na nossa imersão técnica com esse ecossistema que é o Helm Chart, como a gente trabalha com containers ali no Kubernetes de uma forma um pouco mais fácil da gente conseguir fazer a instalação no nosso pacote. Não é isso que a gente discutiu ali, como gerenciar dezenas de manifestos e eixos puros ali do Kubernetes de uma forma que os ambientes ali se trabalhem um pouco mais prático, evitar todo aquele pesadelo de manutenção, de diversos arquivos, se você esquecer de atuar em um valor, ele vai estar quebrando. Mas a gente também não limita a escalabilidade e a gente consegue ganhar tempo de velocidade.

**[00:50]** Um dos maiores delas também é a gente evitar os humanos, é muito comum que a gente digite algo errado. e na pressa, precisava fazer entrega, a gente acaba fazendo o commit e acaba impactando, a esteira a queda, ou eventualmente o ambiente acaba ficando fora. Então, o nosso limite inicial era entender como que o Helm resolvia essa complexidade, operando ali como um dos iniciadores de pacotes, do padrão para o Kubernetes. E durante o curso, nós passamos por cinco pilares práticos e fundamentais. A gente começou explorando os repositórios, buscando por aplicações como que a gente interage no nosso CLI também, para fazer essas buscas nos repositórios, como que a gente adiciona.

**[01:35]** A gente precisou sempre utilizar editores verificáveis, como a Bitnami ou a Prometheus Community. Então, tudo isso vai garantir a segurança e a confiabilidade do seu deploy. Em seguida, eu vou instalar as aplicações. Já completas, já preparadas através dessas imagens disponibilizadas, como que é o PowerGPS. Então, a gente aprendeu ali como que não precisamos aceitar os valores padrões, ou depender ali de valores gerados aleatoriamente, a gente consegue estar modificando isso. E você aprendeu ali assumindo o controle absoluto do seu deploy, tanto utilizando a flag de set, aceitar os valores, como também criando o nosso arquivo de verbos YAML para preencher nossos valores, sobrescrevendo esses valores.

**[02:31]** Mas nós fomos além, a gente foi não só consumir esses pacotes de terceiros, você foi o primeiro que detalhou seus próprios charts, então você viu na prática, utilizando o GoTemplate, como que a gente faz a implementação de recursos para poder fazer a transformação desses manifestos estáticos em configurações dinâmicas e mais flexíveis para o nosso dia a dia. É, com o que a gente conseguiu também, cabe destacar, né? Criou em uma lei esses valores de foco, nit e u, que também podem ser substituídos ali, né? Sobre escritos, como foi o caso ali do replica account, as próprias imagens, né? A definição do nome da imagem, até as portas do nosso container, né? Tanto é que está sendo exposta pelo pod, quanto é que vai estar recebendo ali as requisições, né? Vai estar ouvindo as chamadas.

**[03:19]** Né? Através ali do nosso cluster IP, se for... Se fosse o caso, né? De sempre estar utilizando ele. Então a gente concentrou toda essa questão de parâmetros no nosso arquivo de values. E essa é uma habilidade que permite conseguir empacotar a nossa aplicação dentro da empresa. Se você quiser contribuir no mercado no open source, né? Com o chart resistente, você já vai ter uma base muito boa onde você vai conseguir entender como que ele funciona. Então você já consegue estar aplicando isso no seu dia a dia, né? Com a sua profissão. E como tradicional do software, o nosso desafio é aquela familiar. Então, entregar a nossa estrutura confiável de fácil manutenção é um desafio muito grande. Por conta dessa dinâmica, a nossa dinâmica é muito grande. Então, desde que você está analisando um incidente de produção, você precisa estar fazendo as suas entregas do seu cronograma.

**[04:16]** Então, criar esse tipo de estrutura, unir lá esse tipo de ferramenta, qual tiver que ter, dê em um dia a dia, porque elas te dão mais flexibilidade e otimizam o seu fluxo de trabalho. Você não precisa ficar mais escrevendo 30, 40, 200 linhas de arquivos de manifesto, sendo que depois que você já construiu, basta você fazer algumas alterações. Caso você não precise criar o seu chart, você reutiliza existentes e fazer a instalação deles acaba se tornando muito mais prático. Então, acredito que após essas aulas você tenha uma base e a confiança necessária, não apenas para esses deploys, mas para gerenciar o ciclo de vida completo da aplicação Kubernetes.

**[05:04]** Então, estruture ele, mantenha o controle da versão, continue operando os upgrades, rollback. Com toda essa precisão que a engenharia precisa, que a gente precisa estar garantindo isso no nosso produto. E muito obrigado pela sua companhia e dedicação ao longo desse treinamento. Continuando praticando e aplicando essas receitas nos seus projetos. Um grande abraço e sucesso na sua carreira. Até mais.

---

← [Otimizando Template com Arquivo Values Yaml](../m01-helm-na-pratica/f424-m01-a17-otimizando-template-com-arquivo-values-yaml.md)
