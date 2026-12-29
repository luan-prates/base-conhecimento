---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Prometheus & Grafana"
modulo: "Rules e Alertmanager"
aula: 4
titulo: "Alerting Rules — Conceitos e Sintaxe"
duracao: "04:26"
status: transcrita
conteudo_id: 1437
video_id: "1fd89673-89d4-4c7e-a70e-2c4a10a92e8d"
temas: []
---

# Alerting Rules — Conceitos e Sintaxe

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Prometheus & Grafana](../dp21-prometheus-grafana.md) › [Rules e Alertmanager](dp21-m06-rules-e-alertmanager.md)

← [Recording Rules na Prática](../m06-rules-e-alertmanager/dp21-m06-a03-recording-rules-na-pratica.md) · [Alerting Rules na Prática](../m06-rules-e-alertmanager/dp21-m06-a05-alerting-rules-na-pratica.md) →

## Transcrição

**[00:00]** Bom, então agora que você viu na prática como criar os recording rules, vamos criar agora os alerting rules. E esses alertas, esses rules, eles vão ser os que vão determinar os alertas. que eu vou utilizar no meu ambiente. Então, toda vez que eu quiser criar um alerta onde eu vou definir uma query, vou determinar um valor que deve ser utilizado para disparar esse alerta, ao invés de ficar olhando o dashboard e tudo mais, eu vou sempre criar o alerting rules. Certo? E a forma que é criada, a anatomia do meu ALERT RULE, ele é bem parecido com um RECORDING RULE, certo? Só que eu vou utilizar aqui alguns campos diferentes. Basicamente, eu vou colocar cinco campos, tá? O ALERT, o EXPRESS, o FOR, o LABEL e a ANNOTATION, certo?

**[00:57]** O Express, o EXPR, ele vai retornar o meu resultado. Tem aqui embaixo. Você vê que a estrutura é a mesma. Groups. Vou botar o nome aqui do meu grupo. Vou definir aqui a minha regra. Até aqui é bem parecido. Aqui já começa a mudar um pouco. Porque eu vou definir o alerta e aí eu vou definir aqui o nome do meu alerta. o Express vai ser a minha query, certo? Eu vou botar aqui o meu PROM QR, e aí aqui no caso eu estou utilizando uma Express, que eu defini lá, um Recording Express, ou melhor, um Recording Rule, e aqui eu estou botando a operação de comparação, ou seja, esse alerta aqui, ele vai ser disparado toda vez que eu executar essa query aqui, no caso aqui esse Recording Rule, e ele retornar 0.995 né e foi abaixo de 0.995 porque aqui eu tô querendo uma disponibilidade de 99,5% aí no caso aqui 0.995 beleza e aí no caso aqui né ele vai ser utilizado para ver se o meu alerta tá ativo se o meu express retorna o resultado aqui da sim da positivo ele vai botar o alerta como ativo e aí caso essa query retorne vazio ele vai tá como inativo beleza então sempre que esse cara que ele retornar o resultado tá ativo ou seja vai disparar aí o meu alerta E aí, caso esteja vazio, ele não vai fazer nada, ele vai ficar ali aguardando, certo? Ponto importante, por padrão, o nome dos alertas, eles têm que seguir aqui o padrão Pascal Case, né? Então, aqui você vê que eu boto o maiúsculo, quando tiver uma outra palavra, eu não dou espaço, eu boto aqui maiúsculo a primeira letra, certo? E aí, eu tenho aqui os três estados de um alerta. Como eu falei lá em cima, quando esse cara aqui

**[03:00]** a minha expressão ela retorna valor, ele vai ficar aqui, eu tinha falado acho que o warning, mas na verdade ele fica aqui impending, ele fica ali aguardando, ele fica inativo quando a condição ali é falsa, tá tudo normal, tá inativo, não tá tudo ok, ele entra impending quando a condição ela é verdadeira, mas tá aguardando forta, naquele período ali de tolerância E aí quando passa do período de tolerância ele entra aqui em firing porque a condição persistiu e aí ele dispara o alerta, certo? E assim que tem a oscilação naquele período de impending, ele reinicia o timer ali do fora. Então, putz cara, eu tenho aqui o meu exemplo, eu tô aqui com um valor retornou aqui, tá com menos de 0.995, ele vai entrar ali em pending e, putz, tá ali 30 segundos. E aí, de repente, pô, voltou ali pra mais que 0, voltou pra 1, né? Ele vai zerar.

**[04:03]** e aí desceu de novo aí ele vai voltar para o fora e vai esperar um minuto vai ficar ali em pending e aí caso ele mantenha mais de um minuto ele entra em firing certo então isso aqui é importante você entender para saber configurar da maneira correta e o seu alerta beleza então agora vamos ver isso na prática no próximo vídeo

---

← [Recording Rules na Prática](../m06-rules-e-alertmanager/dp21-m06-a03-recording-rules-na-pratica.md) · [Alerting Rules na Prática](../m06-rules-e-alertmanager/dp21-m06-a05-alerting-rules-na-pratica.md) →
