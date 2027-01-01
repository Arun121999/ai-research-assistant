
evaluation_dataset = [
    {
        "question": "What is Retrieval-Augmented Generation?",
        "expected_keywords": [
            "retrieval",
            "external knowledge",
            "language model"
        ],
        "expected_answer": (
            "RAG retrieves relevant information from external "
            "sources and provides it to a language model "
            "to generate grounded answers."
        ),
        "expected_source": "ai_research_assistant_sample.pdf",
        "should_answer": True
    },
    {
        "question": "Why does RAG divide documents into chunks?",
        "expected_keywords": [
            "smaller",
            "retrieval",
            "context"
        ],
        "expected_answer": (
            "Chunking divides long documents into smaller "
            "sections, making retrieval more focused and "
            "helping fit relevant information into the context."
        ),
        "expected_source": "ai_research_assistant_sample.pdf",
        "should_answer": True
    },
    {
        "question": "What is the purpose of embeddings?",
        "expected_keywords": [
            "vectors",
            "semantic",
            "similar meaning"
        ],
        "expected_answer": (
            "Embeddings represent text as numerical vectors "
            "and help identify text with similar meaning."
        ),
        "expected_source": "ai_research_assistant_sample.pdf",
        "should_answer": True
    },
    {
        "question": "What is the difference between lists and tuples?",
        "expected_keywords": [
            "ordered",
            "mutable",
            "immutable"
        ],
        "expected_answer": (
            "Lists are ordered and mutable, while tuples are "
            "ordered and immutable."
        ),
        "expected_source": "python_fundamentals_reference.pdf",
        "should_answer": True
    },
    {
        "question": "How does Python handle exceptions?",
        "expected_keywords": [
            "try",
            "except",
            "finally"
        ],
        "expected_answer": (
            "Python uses try and except blocks to handle "
            "exceptions, while finally runs whether an "
            "exception occurs or not."
        ),
        "expected_source": "python_fundamentals_reference.pdf",
        "should_answer": True
    },
    {
        "question": "What is inheritance in object-oriented programming?",
        "expected_keywords": [
            "parent class",
            "reuse",
            "behavior"
        ],
        "expected_answer": (
            "Inheritance allows a class to reuse or extend "
            "the behavior of another class."
        ),
        "expected_source": "python_fundamentals_reference.pdf",
        "should_answer": True
    },
    {
        "question": "What is the capital of Japan?",
        "expected_keywords": [],
        "expected_answer": "",
        "expected_source": None,
        "should_answer": False
    }
]
