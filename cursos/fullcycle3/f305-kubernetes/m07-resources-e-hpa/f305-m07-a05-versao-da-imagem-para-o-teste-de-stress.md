---
tipo: material
curso: "Full Cycle 3.0"
disciplina: "Kubernetes"
modulo: "Resources e HPA"
aula: 5
titulo: "Versão da imagem para o teste de stress"
duracao: ""
status: material
conteudo_id: 6988
video_id: ""
temas: []
---

# Versão da imagem para o teste de stress

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Kubernetes](../f305-kubernetes.md) › [Resources e HPA](f305-m07-resources-e-hpa.md)

← [Criando e configurando HPA](../m07-resources-e-hpa/f305-m07-a04-criando-e-configurando-hpa.md) · [Teste de stress com fortio](../m07-resources-e-hpa/f305-m07-a06-teste-de-stress-com-fortio.md) →

## Conteúdo

Na aula "Teste de stress com fortio" a imagem que está sendo utilizada é a wesleywillians/hello-go:v9.6

que é diferente da versão v5.5 usada no deployment.yaml da aula "Aplicando deployment com resources".

 

O que muda é que na versão 5.5 o código do server.go gerava erro após 30 segundos de execução no pod.

Na versão 9.6 este erro após 30 segundos é removido e o teste de stress funcionará normalmente.

 

**Versão 5.5 (wesleywillians/hello-go:5.5)**

 

func Healthz(w http.ResponseWriter, r *http.Request) {

 duration := time.Since(startedAt)

 

 if duration.Seconds() < 10 || duration.Seconds() > 30 {

 w.WriteHeader(500)

 w.Write([]byte(fmt.Sprintf("Duration: %v", duration.Seconds())))

 } else {

 w.WriteHeader(200)

 w.Write([]byte("ok"))

 }

}

 

**Na versão 9.6 (wesleywillians/hello-go:v9.6)**

 

func Healthz(w http.ResponseWriter, r *http.Request) {

 duration := time.Since(startedAt)

 

 if duration.Seconds() < 10 {

 w.WriteHeader(500)

 w.Write([]byte(fmt.Sprintf("Duration: %v", duration.Seconds())))

 } else {

 w.WriteHeader(200)

 w.Write([]byte("ok"))

 }

}

 

Portanto, para que você consiga acompanhar a aula "Teste de stress com fortio", utilize a

imagem wesleywillians/hello-go:v9.6 no deployment.yaml.

---

← [Criando e configurando HPA](../m07-resources-e-hpa/f305-m07-a04-criando-e-configurando-hpa.md) · [Teste de stress com fortio](../m07-resources-e-hpa/f305-m07-a06-teste-de-stress-com-fortio.md) →
