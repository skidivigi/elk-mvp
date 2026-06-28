# Quick Start

## 1. Создание кластера Kind

```bash
kind create cluster \
  --name elk-demo \
  --config kind/cluster.yaml
```

Проверяем:

```bash
kubectl get nodes
```

---

## 2. Создаем Namespace

```bash
kubectl apply -f k8s/namespace.yaml
```

---

## 3. Разворачиваем Headless Service

```bash
kubectl apply -f k8s/elasticsearch-headless.yaml
```

Проверяем:

```bash
kubectl get svc -n observability
```

---

## 4. Разворачиваем Elasticsearch Cluster

```bash
kubectl apply -f k8s/elasticsearch-statefulset.yaml
```

Ожидаем запуск всех Pod:

```bash
kubectl get pods -n observability -w
```

---

## 5. Разворачиваем Kibana

```bash
kubectl apply -f k8s/kibana.yaml
```

Проверяем:

```bash
kubectl get pods -n observability
```

---

## 6. Открываем Kibana

Самый простой вариант — через port-forward.

```bash
kubectl port-forward svc/kibana 5601:5601 -n observability
```

После чего открыть:

```
http://localhost:5601
```

---

# Проверка Elasticsearch

## Cluster Health

```bash
kubectl exec -it elasticsearch-0 -n observability -- \
curl localhost:9200/_cluster/health?pretty
```

---

## Список нод

```bash
kubectl exec -it elasticsearch-0 -n observability -- \
curl localhost:9200/_cat/nodes?v
```

---

## Создание индекса

```bash
kubectl exec -it elasticsearch-0 -n observability -- \
curl -X PUT localhost:9200/demo-logs \
-H "Content-Type: application/json" \
-d '
{
  "settings": {
    "number_of_shards": 2,
    "number_of_replicas": 1
  }
}'
```

---

## Просмотр индексов

```bash
kubectl exec -it elasticsearch-0 -n observability -- \
curl localhost:9200/_cat/indices?v
```

---

## Просмотр Shards

```bash
kubectl exec -it elasticsearch-0 -n observability -- \
curl localhost:9200/_cat/shards?v
```

---

## Добавление документа

```bash
kubectl exec -it elasticsearch-0 -n observability -- \
curl -X POST localhost:9200/demo-logs/_doc \
-H "Content-Type: application/json" \
-d '
{
  "service":"api",
  "level":"ERROR",
  "message":"database timeout"
}'
```

---

## Поиск документа

```bash
kubectl exec -it elasticsearch-0 -n observability -- \
curl localhost:9200/demo-logs/_search?pretty
```

Или через Kibana:

```
Discover
```

Создать Data View:

```
demo-logs*
```

---

# Демонстрация отказоустойчивости

Удалить одну из нод:

```bash
kubectl delete pod elasticsearch-1 -n observability
```

Проверить состояние кластера:

```bash
kubectl exec -it elasticsearch-0 -n observability -- \
curl localhost:9200/_cluster/health?pretty
```

Проверить перераспределение Shards:

```bash
kubectl exec -it elasticsearch-0 -n observability -- \
curl localhost:9200/_cat/shards?v
```

---

# Масштабирование кластера

До двух узлов:

```bash
kubectl scale statefulset elasticsearch \
  --replicas=2 \
  -n observability
```

До трех узлов:

```bash
kubectl scale statefulset elasticsearch \
  --replicas=3 \
  -n observability
```

Проверить:

```bash
kubectl get pods -n observability
```

---

# Удаление кластера

Удалить все ресурсы Kubernetes:

```bash
kubectl delete namespace observability
```

Удалить Kind Cluster:

```bash
kind delete cluster --name elk-demo
```
