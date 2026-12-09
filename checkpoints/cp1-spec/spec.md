# Five acceptance stories

## 1. Intake and route: show language, issue, department, and urgency for French, Spanish, Mandarin, Arabic and English fixtures. Location is a synthetic asset code, not a home address.
**V1 Story**

**Given** a service request in French: "Le lampadaire près du parc Central.Asset789 est cassé depuis deux jours"
**When** the system processes the request  
**Then** it displays:
- Language: French
- Issue: Broken streetlight
- Department: Public Works
- Urgency: Medium
- Asset: Central.Asset789

## 2. Ground each answer in a fictional service KB article. Visibly hold out-of-scope or unsupported content, without guessing.
**V1 Story**

**Given** a resident inquiry in Spanish: "¿Pueden ayudarme con mi solicitud de visa aquí?"
**When** the system analyzes the request against the fictional municipal service KB
**Then** it flags the request as out-of-scope with a message: "Immigration services are not provided by the municipal contact center. Please contact the federal immigration office."

## 3. Show the original and English machine-assisted translation alongside the original-language reply and its English counterpart. The deterministic rehearsal supports only labeled sample phrases, not arbitrary translation.
**V1 Story**

**Given** a Mandarin request: "我社区的Asset456游乐场设备生锈了，可能对孩子有危险" with a machine-assisted translation "The playground equipment in my community Asset456 is rusting and may be dangerous to children"
**When** a draft reply is generated  
**Then** the system displays both:
- Original: "游乐场设备维护回复：我们已记录您的关切。Asset456的设备将由公共工程部进行安全检查。预计在两个工作日内完成。"
- English version: "Playground equipment maintenance reply: We have recorded your concern. The equipment at Asset456 will be safety checked by the Public Works Department. Expected completion within two business days."

## 4. Flag emergency/safety, legal and sensitive cases for a human specialist. No recommendation or approval is offered to these cases.
**V1 Story**

**Given** an Arabic request containing safety concerns: "هناك تسريب مwaters كبير في شارع الملك فيصل وقد يتسبب في انزلاق السيارات"
**When** the system's content classifier identifies safety/emergency keywords
**Then** the request is automatically placed on specialist hold with status: "SPECIALIST_HOLD - SAFETY_EMERGENCY" and no department routing occurs

## 5. Human reviewer can approve, replace with an exact source-grounded text, or reject. Remember the decision and write a minimal audit event. Never deliver a message externally.
**Later Story**

**Given** a service request with a system-generated draft reply requiring human review
**When** a human specialist approves the draft with timestamp and identifier
**Then** the system logs an audit event: "REVIEW_EVENT: Request-ID-RQ789 approved by specialist USER-SPEC-001 at 2026-12-09T14:32:15Z" and marks the request as reviewed without external transmission