# Curriculum, authored independently of the article JSON schema.
MODULES = [
('AI foundations','What intelligence means in computing, and where AI fits into everyday life.','what-is-artificial-intelligence a-short-history-of-ai ai-versus-traditional-software types-of-artificial-intelligence your-first-ai-conversation'),
('Data and representation','How examples become numerical inputs, and why data quality matters.','data-features-labels data-quality-and-splits'),
('Machine learning','Learn from examples, measure error and improve predictions.','how-computers-learn-from-examples machine-learning reinforcement-learning model-evaluation-and-test-sets gradient-descent'),
('Pattern recognition','Recognize categories, estimate quantities and generalize to new examples.','pattern-recognition classification-and-prediction'),
('Neural networks','Explore weights, activation functions, layers and training.','artificial-neurons deep-learning-and-neural-networks'),
('Generative AI','Understand the difference between generating and classifying, and how images are created.','generative-ai image-generation-and-diffusion'),
('Language models','Understand tokens, embeddings, attention and model size.','large-language-models small-language-models tokens embeddings transformers-and-attention training-and-inference sampling-and-temperature reasoning-models'),
('Inside an AI conversation','Follow the path from a request to an answer, including context and refinement.','what-happens-when-you-ask-an-ai-a-question context-windows giving-ai-useful-context refining-a-first-answer'),
('Computer vision','See how pixels and features turn into visual predictions and text.','computer-vision image-classification-and-detection ocr-reading-text-in-images'),
('Audio and video intelligence','Explore speech, sound, temporal patterns and moving images.','audio-and-speech-ai video-and-temporal-ai'),
('Multimodal AI','Combine text, images and documents in a useful conversation.','multimodal-ai working-with-images working-with-documents'),
('Knowledge and retrieval','Find evidence with semantic search, RAG, vector indexes and reranking.','vector-search-and-databases chunking-and-retrieval retrieval-augmented-generation'),
('AI customization','Customize instructions, memory, and model behavior without confusing the mechanisms.','prompt-engineering ai-memory fine-tuning rag-versus-fine-tuning'),
('Connected intelligence','Connect applications safely through APIs, tools and MCP.','connecting-ai-to-applications tool-calling model-context-protocol'),
('AI agents','Understand goal-driven tool use, feedback and controlled execution.','ai-agents designing-reliable-agent-workflows human-approval-and-safe-automation'),
('Agentic AI','Compare agentic systems, coordination and ordinary automation.','agentic-ai multi-agent-systems ai-automation'),
('Building solutions','Choose tools, prototype and measure the value of a solution.','choosing-an-ai-tool-for-a-task building-with-no-code-tools from-idea-to-tested-prototype measuring-the-value-of-automation'),
('Evaluation and responsibility','Check answers, evaluate whole systems and manage risk.','hallucinations-and-uncertainty how-to-evaluate-ai-answers privacy-and-security bias-and-limitations responsible-ai prompt-injection ai-system-evaluation'),
]
MODULE_BY_SLUG={s:(i,j) for i,(_,_,slugs) in enumerate(MODULES,1) for j,s in enumerate(slugs.split(),1)}
