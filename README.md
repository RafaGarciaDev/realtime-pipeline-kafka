# ⚡ Realtime Pipeline com Kafka

Arquitetura de streaming com Kafka: producer publica eventos, consumer processa em tempo real, dados armazenados no Supabase e monitorados em Grafana.

## 🛠️ Stack
`Python 3.11` `Kafka` `Supabase/PostgreSQL` `Grafana` `Docker` `Linux`

## 🏗️ Arquitetura
```
Producer → [Kafka Topic] → Consumer → Supabase → Grafana Dashboard
```

## ⚙️ Como Rodar
```bash
git clone https://github.com/RafaGarciaDev/realtime-pipeline-kafka.git
cd realtime-pipeline-kafka
docker-compose up -d
python src/consumer.py
```

## 🧪 Testes
```bash
pytest tests/ -v
```

## 📌 Funcionalidades
- ✅ Produção de eventos simulados
- ✅ Consumo e processamento em tempo real
- ✅ Cálculo de receita por evento
- ✅ Armazenamento no Supabase
- ✅ Dashboard Grafana em tempo real
