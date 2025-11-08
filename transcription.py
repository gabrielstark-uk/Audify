"""Transcription Module - Stub for basic functionality"""
import os

class AudioTranscriber:
    def __init__(self):
        pass
    
    def transcribe_audio(self, audio, sr):
        """Transcribe audio to text"""
        # Stub implementation
        return [
            {
                "start_time": "0.0s",
                "end_time": "2.0s",
                "content": "[Audio transcription not available in stub mode]",
                "confidence": "0%",
                "is_distant": False
            }
        ]
    
    def align_transcript_with_audio(self, transcript, audio, sr):
        """Align transcript with audio"""
        return transcript
    
    def analyze_transcript_sentiment(self, transcript):
        """Analyze sentiment of transcript"""
        return transcript
    
    def extract_keywords(self, transcript, max_keywords=5):
        """Extract keywords from transcript"""
        return []
    
    def save_transcript_to_file(self, transcript, base_path):
        """Save transcript to files"""
        files = {
            "text": base_path + ".txt",
            "json": base_path + ".json",
            "srt": base_path + ".srt"
        }
        
        # Create simple text file
        with open(files["text"], 'w') as f:
            for segment in transcript:
                f.write(f"{segment['content']}\n")
        
        # Create JSON file
        import json
        with open(files["json"], 'w') as f:
            json.dump(transcript, f, indent=2)
        
        # Create SRT file
        with open(files["srt"], 'w') as f:
            for i, segment in enumerate(transcript, 1):
                f.write(f"{i}\n")
                f.write(f"{segment['start_time']} --> {segment['end_time']}\n")
                f.write(f"{segment['content']}\n\n")
        
        return files
    
    def get_transcript_text(self, transcript):
        """Get full text from transcript"""
        return " ".join([seg["content"] for seg in transcript])
