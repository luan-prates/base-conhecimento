---
tipo: material
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "Pontapé inicial"
aula: 5
titulo: "Docker Desktop - Otimizações para Linux, Mac e Windows"
duracao: ""
status: material
conteudo_id: 14729
video_id: ""
temas: []
---

# Docker Desktop - Otimizações para Linux, Mac e Windows

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [Pontapé inicial](f403-m02-pontape-inicial.md)

← [Review sobre o Docker Desktop](../m02-pontape-inicial/f403-m02-a04-review-sobre-o-docker-desktop.md) · [Objetivos de uma imagem-container de desenvolvimento](../m02-pontape-inicial/f403-m02-a06-objetivos-de-uma-imagem-container-de.md) →

## Conteúdo

##### Docker Desktop - Otimizações para Linux, Mac e Windows

Salve devs, blza?

Na última aula eu falei sobre a instalação do Docker, mencionei sobre as das principais opções de usar Docker na sua máquina, Docker Engine vs Docker Desktop. Para quem vai começar a usar o Docker Desktop, é importante fazer algumas configurações para otimizar o uso de recursos dele na sua máquina. No vídeo que eu citei na aula anterior tem todas estas configurações, veja o vídeo: [https://www.youtube.com/watch?v=99dCerRKO6s](https://www.youtube.com/watch?v=99dCerRKO6s)

Mais abaixo vou citar os pontos importante para você configurar

**- Linux:**

- Configure os recursos que a VM pode utilizar, você pode configurar em Resources o número de core do processor, memória RAM e o tamanho de disco que será usado para imagens, volumes e containers. Faça o devido ajuste conforme for necessário para sua máquina, a qualquer momento você pode reajustar estes valores.
- Configure o Resource Saver em Resources. Esta opção devolve CPU e memória RAM quando não há containers sendo executados, há um timer que será o intervalo de tempo que será verificando esta situação, aplique o intervalo conforme adequado, o valor padrão é a cada 5 min.

**- Mac:**

- Configure os recursos que a VM pode utilizar, você pode configurar em Resources o número de core do processor, memória RAM e o tamanho de disco que será usado para imagens, volumes e containers. Faça o devido ajuste conforme for necessário para sua máquina, a qualquer momento você pode reajustar estes valores.
- Configure o Resource Saver em Resources. Esta opção devolve CPU e memória RAM quando não há containers sendo executados, há um timer que será o intervalo de tempo que será verificando esta situação, aplique o intervalo conforme adequado, o valor padrão é a cada 5 min.
- Verifique na aba General, se o file sharing está marcado como VirtioFS. Isto é muito importante, porque vai trazer mais performance aos volumes Docker.

**- Windows:**

- Configure o Resource Saver em Resources. Esta opção devolve CPU e memória RAM quando não há containers sendo executados, há um timer que será o intervalo de tempo que será verificando esta situação, aplique o intervalo conforme adequado, o valor padrão é a cada 5 min.
- Configure no .wslconfig a opção autoMemoryReclaim. Esta opção fazerá o WSL devolver memória RAM ao Windows quando ver que o uso do WSL está baixo. Veja no tutorial de WSL para entender como configurar esta opção: [https://github.com/codeedu/wsl2-docker-quickstart?tab=readme-ov-file#liberar-memória-ram-do-wsl-2](https://github.com/codeedu/wsl2-docker-quickstart?tab=readme-ov-file#liberar-memória-ram-do-wsl-2)

Com estas configurações, o Docker Desktop terá um uso mais otimizado de CPU e memória.

É isso aí e até a próxima.

---

← [Review sobre o Docker Desktop](../m02-pontape-inicial/f403-m02-a04-review-sobre-o-docker-desktop.md) · [Objetivos de uma imagem-container de desenvolvimento](../m02-pontape-inicial/f403-m02-a06-objetivos-de-uma-imagem-container-de.md) →
