# NotesDost 📚 — Mera RAG AI Assistant

![NotesDost output](assets/output.png)

**By Antrral Pandey** · AI & Machine Learning, Indrashil University

**AWS Student AI Bootcamp (Webinar 3) project, started 30 Dec 2026.**
Webinar: "Build Your Own AI Assistant: RAG with Amazon Bedrock Knowledge Bases"
https://www.youtube.com/watch?v=J92TaexOOqo

## Maine ye kyun banaya

Main StudyShare banata hu jaha students semester notes dhundhte hain, aur khud
manual QA seekhte hue mere paas bhi notes ka dher lag gaya hai. Problem ye thi
ki jawab notes me hota hai, lekin dhundhne me time jata hai. Webinar 3 me RAG
seekha toh idea aaya — ek assistant jo sirf mere notes se jawab de, source ke
saath, aur jawab na mile toh guess karne ke bajaye saaf bol de. Isi liye naam
rakha **NotesDost**. QA me bhi yahi rule hai: evidence nahi, toh claim nahi.

## Project idea

Ek AI assistant jo sirf **tumhare apne notes** se answer de — guess nahi karega,
aur har answer ke saath **source citation** dega. Sample notes abhi QA basics,
AWS Bedrock RAG, aur StudyShare par hain. Apni semester PDFs/notes add karte hi
ye StudyShare ka real feature ban sakta hai.

## RAG flow (simple words me)

1. **Documents** — notes/PDFs (`docs/` folder, AWS me S3 bucket)
2. **Chunks** — documents chhote pieces me split hote hain
3. **Embeddings + Vector store** — har chunk ka meaning number-vector me store hota hai
   (AWS: Titan Embeddings + OpenSearch Serverless, Bedrock khud manage karta hai)
4. **Retrieval** — question se sabse relevant chunks dhundhe jate hain
5. **Generation** — foundation model un chunks ko padhkar answer likhta hai, citations ke saath

## Mode 1: Local demo (abhi chal raha hai, zero cost)

Koi AWS account, API key ya bill nahi chahiye. Retrieval local TF-IDF se hota hai,
answer notes ke best chunk se banta hai.

```bash
cd rag-ai-assistant
python3 app.py
# Browser me kholo: http://localhost:8000
```

Apne notes add karne ke liye `docs/` me `.md` ya `.txt` file daalo aur app restart karo.

Tests chalane ke liye:

```bash
python3 -m unittest discover tests -v
```

## Mode 2: Real AWS — Amazon Bedrock Knowledge Bases

> ⚠️ Iske liye apna **AWS account** chahiye (Builder ID se alag hota hai).
> Kuch resources (khaas karke OpenSearch Serverless vector store) par **cost lag sakta hai**.
> Pehle billing alert set karo, pricing check karo, aur seekhne ke baad resources delete kar do.
> Bina samjhe paid resources create mat karo.

Steps:

1. AWS Console me **Amazon S3** bucket banao, `docs/` ki files upload karo.
2. **Amazon Bedrock** console kholo → **Model access** me embedding model
   (Amazon Titan Text Embeddings) aur ek chat model (jaise Amazon Nova Lite) enable karo.
3. Bedrock → **Knowledge Bases** → **Create knowledge base**
   - Data source: tumhara S3 bucket
   - Embeddings model: Titan Text Embeddings
   - Vector store: quick create (OpenSearch Serverless)
4. Knowledge base banne ke baad **Sync** karo taaki documents ingest ho jayein.
5. Knowledge Base ID copy karo, phir:

```bash
pip install boto3
export AWS_REGION=us-east-1
export BEDROCK_KNOWLEDGE_BASE_ID=your-kb-id
export BEDROCK_MODEL_ARN=arn:aws:bedrock:us-east-1::foundation-model/amazon.nova-lite-v1:0
python3 bedrock_rag.py "What is regression testing?"
```

Answer Bedrock model likhega aur sources S3 file URIs ke roop me print honge.

## Files

| File | Kaam |
|---|---|
| `app.py` | Local RAG demo server (retrieval + answer + citations) |
| `index.html` | Chat UI |
| `bedrock_rag.py` | AWS mode — Bedrock Knowledge Bases `RetrieveAndGenerate` call |
| `docs/` | Sample notes (apne notes yahi add karo) |
| `tests/` | Retrieval tests — sahi source se answer aata hai ya nahi |

## Next steps

- [ ] Apni ek real subject PDF ko text me convert karke `docs/` me add karo, phir questions test karo
- [ ] AWS account + billing alert ke baad Bedrock Knowledge Base banao aur `bedrock_rag.py` chalao
- [ ] Chat UI ko AWS mode se connect karo (Lambda + API Gateway ya simple backend)
- [ ] Webinar 4 project: Strands Agents + MCP tool-using agent (isi assistant ko tools do —
      jaise notes search, quiz banana, study plan)
