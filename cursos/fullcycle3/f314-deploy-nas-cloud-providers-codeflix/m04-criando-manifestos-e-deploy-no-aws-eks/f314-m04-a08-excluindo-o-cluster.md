---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Deploy nas Cloud Providers - Codeflix"
modulo: "Criando manifestos e Deploy no AWS EKS"
aula: 8
titulo: "Excluindo o Cluster"
duracao: "01:26"
status: transcrita
conteudo_id: 14964
video_id: "0043079d-2e67-41c9-bfd5-c0dd0e62b32b"
temas: []
---

# Excluindo o Cluster

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Deploy nas Cloud Providers - Codeflix](../f314-deploy-nas-cloud-providers-codeflix.md) › [Criando manifestos e Deploy no AWS EKS](f314-m04-criando-manifestos-e-deploy-no-aws-eks.md)

← [Atualizando o Cluster](../m04-criando-manifestos-e-deploy-no-aws-eks/f314-m04-a07-atualizando-o-cluster.md) · [Primeiro Deployment](../m04-criando-manifestos-e-deploy-no-aws-eks/f314-m04-a09-primeiro-deployment.md) →

## Transcrição

**[00:00]** Pessoal, meu Node Group já foi atualizado, como nós podemos observar aqui no console da AWS. Estamos agora na versão 1.30 e nós podemos inclusive rodar aqui no nosso terminal o comando QCTL GET Nodes e nós veremos aqui essa alteração. Nós temos aqui o nosso Node na versão 1.29 e esse Node aqui refere-se ao Node Group que nós gerenciamos. esse Node aqui refere-se ao Node Group que nós gerenciamos. Já o nosso outro Node, ele está no Node Group que nós acabamos de atualizar, podemos verificar aqui que a versão é 1.30. Mas para nós finalizarmos essa parte, eu gostaria de mostrar para vocês como é possível nós excluirmos o nosso cluster muito facilmente utilizando o EKS CTL, tá? Para que sempre que você precisar excluir o cluster, quando você finalizar os estudos do dia, você pode excluir o cluster, quando você finalizar os estudos do dia, você pode excluir o seu cluster para não ter nenhum gasto adicional. Bom, nós podemos simplesmente executar aqui eksctl delete cluster, informar o nome do nosso cluster, name, e podemos passar aqui hello cluster.

**[01:00]** Porém, existe uma forma mais simples que é utilizando o parâmetro f, onde nós informamos o nosso arquivo de configuração, cluster.eml existe uma forma mais simples que é utilizando o parâmetro f, onde nós informamos o nosso arquivo de configuração, cluster ponto e email. E é isso. Nós executamos esse comando aqui e o nosso cluster será excluído e claro que esse comando também demora bastante tempo, porque ele vai fazer o delete de cada uma das stacks que foram criadas. Dessa forma nós finalizamos mais uma aula, espero que você tenha gostado. Ve

---

← [Atualizando o Cluster](../m04-criando-manifestos-e-deploy-no-aws-eks/f314-m04-a07-atualizando-o-cluster.md) · [Primeiro Deployment](../m04-criando-manifestos-e-deploy-no-aws-eks/f314-m04-a09-primeiro-deployment.md) →
