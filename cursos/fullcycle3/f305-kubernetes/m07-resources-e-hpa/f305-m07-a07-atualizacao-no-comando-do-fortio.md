---
tipo: material
curso: "Full Cycle 3.0"
disciplina: "Kubernetes"
modulo: "Resources e HPA"
aula: 7
titulo: "Atualização no comando do Fortio"
duracao: ""
status: material
conteudo_id: 7369
video_id: ""
temas: []
---

# Atualização no comando do Fortio

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Kubernetes](../f305-kubernetes.md) › [Resources e HPA](f305-m07-resources-e-hpa.md)

← [Teste de stress com fortio](../m07-resources-e-hpa/f305-m07-a06-teste-de-stress-com-fortio.md) · [Entendendo volumes persistentes](../m08-statefulsets-e-volumes-persistentes/f305-m08-a01-entendendo-volumes-persistentes.md) →

## Conteúdo

Olá pessoal, tudo bem?

 Com a atualização do kubectl para a versão 1.21, o parâmetro **--generator** do comando

```
$ kubectl run -it --generator=run-pod/v1 fortio --rm --image=fortio/fortio -- load -qps 800 -t 120s -c 70 "http://goserver-service/healthz"
```

passou a não ser mais suportado, apresentando o erro *"Error: unknown flag: --generator".*

Para a realização do teste, execute o comando sem este parâmetro, ficando da seguinte maneira:

```
$ kubectl run -it fortio --rm --image=fortio/fortio -- load -qps 800 -t 120s -c 70 "http://goserver-service/healthz"
```

Com isto, será possível ver os pods escalando no teste de stress.

 

É isto aí e até a próxima!

---

← [Teste de stress com fortio](../m07-resources-e-hpa/f305-m07-a06-teste-de-stress-com-fortio.md) · [Entendendo volumes persistentes](../m08-statefulsets-e-volumes-persistentes/f305-m08-a01-entendendo-volumes-persistentes.md) →
