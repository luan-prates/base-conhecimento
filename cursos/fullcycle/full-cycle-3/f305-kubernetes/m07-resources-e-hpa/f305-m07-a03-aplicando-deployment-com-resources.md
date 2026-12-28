---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Kubernetes"
modulo: "Resources e HPA"
aula: 3
titulo: "Aplicando deployment com resources"
duracao: "03:31"
status: transcrita
conteudo_id: 6871
video_id: "fea9d526-0756-46ab-a1a3-112409012286"
temas: []
---

# Aplicando deployment com resources

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Kubernetes](../f305-kubernetes.md) › [Resources e HPA](f305-m07-resources-e-hpa.md)

← [Entendendo utilização de Resources](../m07-resources-e-hpa/f305-m07-a02-entendendo-utilizacao-de-resources.md) · [Criando e configurando HPA](../m07-resources-e-hpa/f305-m07-a04-criando-e-configurando-hpa.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora que você entendeu, e eu espero que você tenha entendido toda essa história aí de resources, o que eu quero fazer aqui agora com você. Eu quero aplicar esse deployment, botar esse deployment para funcionar, para você ver que a parada funciona com os nossos resources e depois eu quero mostrar como que a gente consegue inclusive ver esses resources aí em ação. Então o que eu vou fazer aqui vai ser o seguinte, vou dar um kubectl apply-f deployment aqui, ele vai aplicar o meu deployment e agora ele vai começar a matar o nosso camarada aqui que ele botou para subir. Deixa funcionar o probe. Beleza, está funcionando aqui o nosso pod. Show de bola galera. Agora que esse nosso pod está funcionando, o que que eu vou fazer no final das contas? Uma das nossas alternativas para a gente ver esse cara é o kubectl top. Então vou dar um kubectl top, vou passar o nome do meu pod e vamos ver. kubectl pod top? top pod, toda vez eu esqueço, é top pod e o nome do meu pod. Show de bola, vamos lá. kubectl top pod, o nome do meu pod e aí o que vai acontecer? Ele vai mostrar aqui pra mim como que está o meu consumo.

**[01:43]** Então aqui ele vai mostrar aqui pra gente o nosso consumo e aqui ele também vai mostrar aqui em relação à parte de memória. Então essa aqui é uma das alternativas importantes que a gente vai ter. Agora que nós temos essa opção com a gente, você vai perceber que se eu começar a utilizar muito essa máquina, essa máquina ela vai chegar, essa máquina não, esse pod ele vai chegar no limite e ele vai começar a usar todo esse limite, não vai mais conseguir servir as requisições e daí ele vai engasgar o nosso serviço, vai acontecer como em qualquer outra máquina. Então uma vez que você faz isso, você está delimitando e pra você escalar basta você, nesse caso, criar mais réplicas.

**[02:38]** Então a partir de agora nós estamos, vamos dizer assim, prontos pra gente poder criar mais réplicas e conforme a gente cria mais réplicas e a gente começa a acessar os services, o que vai acontecer? O Kubernetes vai começar a fazer o balanceamento de carga para que nós tenhamos, vamos dizer, uma distribuição mais igual para que a gente possa trabalhar com mais pods aguentando todo o acesso, mas mesmo assim limitando o uso de recursos aí dentro do nosso cluster. Maravilha? No nosso próximo vídeo nós vamos falar sobre o tão querido assunto chamado de HPA. Então te vejo lá!

---

← [Entendendo utilização de Resources](../m07-resources-e-hpa/f305-m07-a02-entendendo-utilizacao-de-resources.md) · [Criando e configurando HPA](../m07-resources-e-hpa/f305-m07-a04-criando-e-configurando-hpa.md) →
