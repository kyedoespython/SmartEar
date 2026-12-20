# SmartEar

An audio capturing to summarisation pipeline made simple with flask

## Application Architecture

```mermaid
flowchart TD
    subgraph "SmartEar Application"
        direction TB
        A[Flask API Server] --> B[Initialisation Class]
        A --> C[AudioProcessing Class]
        A --> D[AI Client (Groq)]
        
        subgraph "Audio Capture"
            B --> E[csp.start_capture()]
            E --> F[System Audio Input]
        end
        
        G[AudioProcessing.start()] --> H[Process Audio Data]
        H --> I[Summarisation]
        
        D --> J[Groq API]
        D --> K[Ollama Local Model]
        
        style A fill:#f9f,stroke:#333,stroke-width:2px
        style B fill:#bbf,stroke:#333,stroke-width:1px
        style C fill:#bbf,stroke:#333,stroke-width:1px
        style D fill:#bfb,stroke:#333,stroke-width:1px
    end
```

**Components:**
- **Initialisation**: Manages application initialization and audio recording
- **AudioProcessing**: Handles audio processing functions (start/stop/process)
- **AI Client**: Interfaces with Groq and Ollama APIs for AI processing
- **Flask API**: Provides endpoints for status and initialisation

