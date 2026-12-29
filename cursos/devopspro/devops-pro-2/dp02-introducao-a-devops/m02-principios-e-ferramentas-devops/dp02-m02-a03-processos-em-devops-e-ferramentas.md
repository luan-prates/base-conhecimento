---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Introdução a DevOps"
modulo: "Princípios e Ferramentas DevOps"
aula: 3
titulo: "Processos em DevOps e Ferramentas"
duracao: "06:25"
status: transcrita
conteudo_id: 8
video_id: "7c00b104-2c87-4913-a224-d7c1ff19f93a"
temas: []
---

# Processos em DevOps e Ferramentas

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Introdução a DevOps](../dp02-introducao-a-devops.md) › [Princípios e Ferramentas DevOps](dp02-m02-principios-e-ferramentas-devops.md)

← [O framework CALMS para DevOps](../m02-principios-e-ferramentas-devops/dp02-m02-a02-o-framework-calms-para-devops.md) · [DevOps e o Mercado](../m03-devops-e-o-mercado/dp02-m03-a01-devops-e-o-mercado.md) →

## Transcrição

**[00:00]** Bom, então agora que você sabe o que é DevOps, toda a parte teórica em volta das três maneiras, do COMS, está a hora que você provavelmente está esperando aí onde eu vou falar sobre ferramentas. Eu vou falar agora sobre os processos da cultura DevOps e as ferramentas envolvidas. Mas é importante pensar o seguinte, a ferramenta tem que complementar. Ela não vai ser um fator decisivo para você utilizar e implementar DevOps, já que DevOps está ligado a cultura, automação, processos, a ferramenta vai só te auxiliar. Na escala de ferramentas, vamos entender os processos. Lembra que eu falei lá na primeira aula sobre as etapas para desenvolvimento de um software, onde eu tenho o planejamento, eu tenho o desenvolvimento, teste, a implantação.

**[00:52]** Então, aqui em DevOps eu também tenho esses caras. Só que como mostra aqui no símbolo, esse movimento, ele é infinito. Por quê? Porque eu estou sempre voltando nas etapas. Então, eu tenho aqui o planejamento, onde eu vou fazer todo o planejamento, levantamento de requisito com o cliente sobre o que eu vou entregar. A codificação, onde o desenvolvedor vai realmente codificar o software. A etapa de build, que é a construção da entrega daquele artefato que foi codificado. A parte de teste, onde eu vou testar a minha aplicação, depois de construir a minha aplicação para ser entregue, eu vou testar ela, depois eu vou criar uma entrega. Depois de codificado, construído e testado, posso criar uma entrega daquela minha aplicação, daquela nova feature, das minhas correções.

**[01:45]** Depois eu vou entregar isso em um ambiente, pela etapa de deploy, e depois eu vou operar essa minha versão para verificar o que está acontecendo. E depois do deploy, eu vou fazer a operação, eu vou executar ele em um ambiente, eu vou tratar que a minha aplicação esteja no ar e para o usuário utilizar. Mas eu também tenho que ter o monitoramento, eu tenho que ter a observabilidade não só da minha aplicação, mas também da minha infraestrutura para poder coletar os dados, dar o feedback para as equipes e voltar aqui ao planejamento. Então, esse ciclo é infinito. Por isso que o símbolo DevOps é esse símbolo do infinito, porque você vai executar todas as etapas e depois você vai voltar para todas elas.

**[02:37]** Então, você vai ter sempre a etapa de planejamento, de desenvolvimento, de build, de teste, release, deploy, operação e monitoramento. Isso sempre vai acontecer. E é claro que para cada uma dessas etapas eu tenho uma ferramenta, ou melhor, eu tenho várias ferramentas para implementar esses processos. Na parte de planejamento, você vai utilizar ferramentas de gestão de projetos como o Jira, Azure DevOps, o GitLab também tem essas ferramentas para gerenciamento. Na parte de codificação você vai utilizar ferramentas de desenvolvimento como VS Code, Eclipse, Git, você vai utilizar bastante para versionamento de código. Na parte de build, você vai utilizar os gerenciadores de dependência de cada aplicação.

**[03:28]** Então, se você está trabalhando com aplicações em Node, você vai utilizar o NPM. Se você vai trabalhar com .NET, você vai utilizar o Nuget. Se você trabalha com Java, vai utilizar o Maven. Percebe que tecnologia tem uma ferramenta ali que vai te ajudar em uma etapa. Se você, por exemplo, trabalha com Java, provavelmente você vai trabalhar com Eclipse. Se você trabalha com Node, .NET, Python, você vai utilizar aqui o VS Code. Isso aqui é só um exemplo. Você pode utilizar outras ferramentas também para cada tecnologia. Se você trabalha com .NET, você vai utilizar outras ferramentas também para cada tecnologia. Se você trabalha com .NET, você vai utilizar o Visual Studio. O Python também tem outras ferramentas. Agora eu esqueci o nome. Acho que é PyCharm, se não me engano. Acho que é o PyCharm, porque eu uso o DeskCode. Mas tem o PyCharm. Você tem, cara, várias ferramentas para cada tecnologia que você utiliza.

**[04:25]** Você não vai aprender todas elas. Você vai aprender a que você vai utilizar na tecnologia que você trabalha, que a sua empresa adota. Depois do build, da criação do build com os gerenciadores de pacotes e a ferramenta de compilação, você vai ter a etapa de teste. Aí tem ferramentas como o Selenium, JUnit, Mocha, ferramentas que vão te auxiliar no processo de teste aí tem ferramentas como selênio de unit no boca ferramentas que vão te auxiliar no processo de teste e depois você vai ter aqui as ferramentas de se a esse vídeo interação contínua e depois e delivery contínuo como Jenkins como GitHub action de kitlab acaba que eu não coloquei aqui mas tem um kitlab também ferramentas que vão te ajudar no processo de automação, de criação da release e o deploy no ambiente. E para fazer o deploy e a operação no ambiente, você tem ferramentas como Terraform, Ansible, Docker, Kubernetes, você pode rodar também VMs, você pode trabalhar com DevOps utilizando máquinas virtuais.

**[05:26]** Não tem essa de que, ah, para trabalhar com DevOps eu preciso de containers. Não, você pode, quando eu falo em DevOps, eu estou falando em automação, cultura, baseada em pessoas e junção de equipe. Então, cara, você pode fazer isso utilizando máquinas virtuais, não tem problema nenhum. É claro que você vai ter mais eficiência utilizando essas tecnologias aqui. E, além disso, você vai ter as ferramentas de monitoramento, como Grafana, Prometeus, ferramentas que vão te ajudar a coletar as métricas, os dados da sua aplicação, para voltar e fazer o feedback. Então, o foco aqui da formação DevOps Pro é entender essas etapas e utilizar a ferramenta adequada em cada um desses processos. É claro que eu não vou te mostrar todas essas ferramentas aqui, mas eu vou te mostrar as principais do mercado para que você consiga implementar aí na sua empresa, utilizando no fluxo ali corretamente e em cada etapa como deve ser feito.

---

← [O framework CALMS para DevOps](../m02-principios-e-ferramentas-devops/dp02-m02-a02-o-framework-calms-para-devops.md) · [DevOps e o Mercado](../m03-devops-e-o-mercado/dp02-m03-a01-devops-e-o-mercado.md) →
