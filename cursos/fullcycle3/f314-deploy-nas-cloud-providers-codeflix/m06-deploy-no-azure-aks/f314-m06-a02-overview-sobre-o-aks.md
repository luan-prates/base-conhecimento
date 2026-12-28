---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Deploy nas Cloud Providers - Codeflix"
modulo: "Deploy no Azure AKS"
aula: 2
titulo: "Overview sobre o AKS"
duracao: "04:50"
status: transcrita
conteudo_id: 14992
video_id: "a9faf127-76e7-42b4-a81d-b3210218f1ab"
temas: []
---

# Overview sobre o AKS

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Deploy nas Cloud Providers - Codeflix](../f314-deploy-nas-cloud-providers-codeflix.md) › [Deploy no Azure AKS](f314-m06-deploy-no-azure-aks.md)

← [Introdução](../m06-deploy-no-azure-aks/f314-m06-a01-introducao.md) · [Criando o primeiro cluster](../m06-deploy-no-azure-aks/f314-m06-a03-criando-o-primeiro-cluster.md) →

## Transcrição

**[00:00]** Pessoal, o serviço que nós iremos utilizar é o Azure AKS, ou Azure Kubernetes Service, que nada mais é do que um serviço gerenciado do Azure para nós trabalharmos com Kubernetes, tá bom? E o que significa um serviço gerenciado? Quer dizer que nós não precisamos nos preocupar em criar os recursos, em atualizar os recursos, em dar manutenção nesses recursos, porque o próprio Cloud Provider gerencia para nós, tá? Porém, nós sabemos que um cluster Kubernetes ele é formado por vários componentes de uma forma mais geral nós temos ali o control plane e o data plane, tá? Ali no data plane é onde de fato nós rodamos os nossos pods os pods que compõem a nossa aplicação, porém toda a parte de gerenciamento do cluster, o scheduler a API e tudo mais roda ali no control plane, beleza?

**[00:47]** E é justamente o control plane que é gerenciado pelo Azure. As máquinas virtuais que vão rodar todos os nossos pods das nossas aplicações são gerenciadas por nós mesmos. Nós temos aqui na documentação oficial do Azure uma visão geral do AKS, tá? E ele mostra aqui primeiro, nós como usuários temos a definição da nossa aplicação, do nosso workload, nós utilizamos a API do Kubernetes para nos comunicarmos com o control plane, esse sim totalmente gerenciado pelo Azure, nós temos aqui Azure Managed Control Plane e esse control plane é quem faz o schedule de todos os nossos pods nas nossas máquinas virtuais, então ele coloca aqui Customer VMs, ou seja, as VMs do cliente, as nossas máquinas virtuais. Certo? Porém, existem algumas outras opções, tá?

**[01:34]** No momento da gravação dessa aula, nós temos aqui em Preview o Automatic, tá? Que é um tier do AKS onde os nodes são gerenciados para nós. Nós não precisamos gerenciar. Então, o próprio Azure gerencia esses nodes por nós ou para nós. Porém, no standard, nós temos aqui que nós precisamos gerenciar esses nodes. E o automatic, como você pode observar aqui, ele está em preview. Então, nós não temos nem o SLA. Então, isso daqui é simplesmente experimental por enquanto, simplesmente para testar, para dar feedback até o momento da gravação da aula. E bom, aqui nessa tabela, nós podemos observar também a parte de custos, que é algo muito importante. Nós temos aqui que essa parte do Automatic, que ainda está em preview, é 10 centavos de dólar por cluster por hora.

**[02:29]** Então, você pode observar que é inclusive o mesmo valor que é cobrado ali na AWS. E a parte de standard, que não está em preview mais, que é o que todo mundo utiliza em produção, nós temos aqui algumas opções de precificação. Muito interessante que nós temos aqui uma parte de free tier para nós testarmos tá então nós não precisamos pagar pelos recursos pelo cluster pelo control plane nós pagamos simplesmente pelas máquinas virtuais que nós utilizamos para rodar os nossos workloads porém as máquinas que compõem o control plane elas são gratuitas para nós beleza mas nós não temos nenhum SLA aqui nós não temos nenhuma garantia então não é muito garantido não é muito recomendado melhor dizendo para nós rodarmos ali o nosso ambiente de produção beleza para nós rodarmos em produção recomendada a estande de ti onde nós vamos ser cobrado aqui os mesmos 10 centavos de dólar por cluster por hora e nós temos também o primeiro tio aí que é realmente para quando nós temos workload que são muito críticos, nós temos essa opção de utilizar o Premium Tier, que é bem mais caro, 60 centavos de dólar.

**[03:32]** Mas um diferencial em relação a AWS, pelo menos no momento da gravação da aula, é essa Free Tier aqui que nós iremos utilizar no decorrer das nossas aulas. Porém, já frisando que essa parte aqui é simplesmente relacionada ao control plane. Ainda assim, nós temos as máquinas virtuais utilizadas para rodar os nossos pods. Que caso você tenha aquela subscription free de 12 meses, você pode utilizar máquinas que fazem parte dessa free tier, tá? Caso contrário, você precisa selecionar suas máquinas Os tamanhos que tenham disponíveis E você vai precisar pagar por todos os recursos computacionais utilizados Não só computacionais, mas todos os recursos que você vai precisar Para rodar a sua aplicação Se você precisa de um disco, você vai precisar pagar por esse disco A parte de comunicação, de tráfego, da sua virtual network, inbound, outbound, toda essa parte aí, você precisa pagar, beleza?

**[04:34]** Então, acho que já deu para nós termos uma noção, é muito semelhante ao que nós já vimos ali no AWS e com certeza facilita a nossa vida, não precisamos gerenciar o control plane. Espero que você tenha gostado. Na próxima aula nós já vamos começar ali a colocar a mão na massa. Beleza? Vejo você lá.

---

← [Introdução](../m06-deploy-no-azure-aks/f314-m06-a01-introducao.md) · [Criando o primeiro cluster](../m06-deploy-no-azure-aks/f314-m06-a03-criando-o-primeiro-cluster.md) →
