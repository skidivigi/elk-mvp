# ELK Stack MVP (Docker Compose + Kubernetes)

Учебный проект по изучению ELK Stack и архитектуры Elasticsearch.

Проект разделен на две независимые части:

* **elk-compose-mvp** — понять полный pipeline доставки логов.
* **elk-kind-cluster** — понять устройство Elasticsearch-кластера, shards, replicas и работу StatefulSet.

---

# Цели проекта

Изучить:

* ELK Stack
* Logstash pipeline
* Elasticsearch
* Kibana
* Alerting
* StatefulSet
* Headless Service
* Cluster Discovery
* Shards
* Replicas
* Cluster Health
* Kubernetes

---

# Проект 1. Docker Compose

## Архитектура

```text
FastAPI
    │
    │ JSON logs
    ▼
Logstash
    │
    ▼
Elasticsearch
    │
    ▼
Kibana
```

## Что реализовано

* FastAPI приложение
* генерация JSON логов
* отправка логов в Logstash
* обработка pipeline
* индексация в Elasticsearch
* просмотр логов через Kibana Discover
* создание Data View
* базовые Alert Rules
* базовые Connectors

---

## Что изучается

### Logstash

* input
* filter
* output
* mutate
* json codec

### Elasticsearch

* index
* document
* mapping
* search
* aggregations

### Kibana

* Discover
* Dashboard
* Rules
* Connectors

---

## Pipeline

```text
Client
    │
    ▼
FastAPI

    │ JSON

    ▼
Logstash

    │ filter

    ▼
Elasticsearch

    │

    ▼
Kibana
```

---

# Проект 2. Kubernetes (Kind)

Основная задача — изучить внутреннее устройство Elasticsearch-кластера.

---

## Архитектура

```text
                   Kibana
                     │
                     │
                Elasticsearch
        ┌────────────┼────────────┐
        │            │            │
      es-0         es-1         es-2
```

Развернуто в Kubernetes с использованием StatefulSet.

---

## Используемые ресурсы Kubernetes

* Namespace
* StatefulSet
* Headless Service
* Deployment
* Service
* PersistentVolumeClaim

---

## Что изучается

### StatefulSet

Почему Elasticsearch использует StatefulSet вместо Deployment.

Получение постоянного имени:

```text
elasticsearch-0
elasticsearch-1
elasticsearch-2
```

---

### Headless Service

Используется для DNS между узлами.

Пример:

```text
elasticsearch-0.elasticsearch
elasticsearch-1.elasticsearch
elasticsearch-2.elasticsearch
```

---

### Cluster Discovery

Узлы автоматически находят друг друга.

Используются параметры:

```text
cluster.initial_master_nodes
discovery.seed_hosts
```

---

### Shards

Индекс делится на части.

```text
logs

├── shard 0
├── shard 1
└── shard 2
```

Каждый shard может находиться на отдельной ноде.

---

### Replica

Каждый Primary shard может иметь Replica.

```text
Primary

↓

Replica
```

Используется для:

* отказоустойчивости
* ускорения чтения

---

### Cluster Health

Состояния:

#### Green

Все Primary и Replica доступны.

#### Yellow

Primary доступны.

Replica отсутствуют.

Например:

* одна нода
* replicas = 1

---

#### Red

Потеряны Primary shard.

Часть данных недоступна.

---

### Cluster API

Изучены команды:

```bash
_cluster/health

_cat/nodes

_cat/shards

_cat/indices
```

---

### Отказоустойчивость

Во время работы удаляется pod:

```bash
kubectl delete pod elasticsearch-1
```

После чего анализируется:

* перераспределение shard
* состояние Cluster Health
* восстановление Replica

---

# Что удалось изучить

Docker Compose MVP позволил разобраться:

* как приложения отправляют логи
* как Logstash обрабатывает события
* как Elasticsearch хранит документы
* как Kibana выполняет поиск и визуализацию

---

Kind MVP позволил разобраться:

* как строится Elasticsearch Cluster
* зачем нужен StatefulSet
* как работают Headless Service
* как происходит Cluster Discovery
* как распределяются Shards
* зачем нужны Replicas
* что означают Green / Yellow / Red состояния
* как кластер переживает отказ узла

---

# Полученные навыки

* Docker Compose
* Kubernetes (Kind)
* StatefulSet
* Headless Service
* Elasticsearch Cluster
* Kibana
* Logstash
* JSON Logging
* Search API
* Aggregations
* Alerting
* Cluster Health
* Shards
* Replicas

---

# Итог

Проекты позволяют пройти путь от простой системы централизованного логирования до понимания архитектуры распределенного Elasticsearch-кластера.

Первый проект показывает движение логов по всей системе.

Второй показывает внутреннее устройство Elasticsearch и принципы отказоустойчивости, используемые в production-кластерах.
