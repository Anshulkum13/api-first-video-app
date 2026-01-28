🚀 API-First Video App
Architecture: React Native (Thin Client) + Flask + MongoDB.

Key Features:

Zero-Logic Frontend: The mobile app only renders what the API provides.

Masked Video Streams: YouTube IDs are never exposed to the client. The backend issues signed playback_tokens for security.

JWT Auth: Secure session management.

Dev Note (The SSL Pivot): Encoutered local network SSL handshake restrictions with MongoDB Atlas. Pivoted to a local MongoDB configuration.