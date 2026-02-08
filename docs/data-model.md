# Modelo de dados

## Users

- id
- name
- email
- hashed_password
- role
- created_at
- updated_at

## Incidents

- id
- title
- description
- service
- impact (1-5)
- urgency (1-5)
- priority (baixa/media/alta/critica)
- status (open/em_atendimento/resolved/closed)
- assignee_id
- created_by
- created_at
- updated_at

## Comments

- id
- incident_id
- author_id
- text
- created_at

## AuditLogs

- id
- actor_id
- action
- entity
- entity_id
- before_json
- after_json
- created_at
