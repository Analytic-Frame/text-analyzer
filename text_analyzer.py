#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Text Analyzer Tool
Word count, sentence analysis, most common words
"""

import re
from collections import Counter

def analyze_text(text):
    """Analyze text"""
    
    # Word count
    words = re.findall(r'\b\w+\b', text.lower())
    word_count = len(words)
    
    # Character count
    char_count = len(text)
    char_no_space = len(text.replace(' ', ''))
    
    # Sentence count
    sentences = re.split(r'[.!?]+', text)
    sentences = [s.strip() for s in sentences if s.strip()]
    sentence_count = len(sentences)
    
    # Average sentence length
    if sentence_count > 0:
        avg_sentence_length = word_count / sentence_count
    else:
        avg_sentence_length = 0
    
    # Most common words (stopwords filtered)
    stopwords = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at',
                 'to', 'for', 'of', 'with', 'by', 'from', 'as', 'is', 'was',
                 'are', 'were', 'been', 'be', 'have', 'has', 'had', 'do',
                 'does', 'did', 'will', 'would', 'could', 'should', 'may',
                 'might', 'must', 'can', 'this', 'that', 'these', 'those',
                 'i', 'you', 'he', 'she', 'it', 'we', 'they', 'what', 'which',
                 'who', 'when', 'where', 'why', 'how', 'all', 'each', 'every',
                 'both', 'few', 'more', 'most', 'other', 'some', 'such', 'no',
                 'nor', 'not', 'only', 'own', 'same', 'so', 'than', 'too',
                 'very', 'just', 'about'}
    
    filtered_words = [w for w in words if w not in stopwords and len(w) > 2]
    most_common = Counter(filtered_words).most_common(10)
    
    # Paragraph count
    paragraphs = [p for p in text.split('\n\n') if p.strip()]
    paragraph_count = len(paragraphs)
    
    return {
        'word_count': word_count,
        'char_count': char_count,
        'char_no_space': char_no_space,
        'sentence_count': sentence_count,
        'avg_sentence_length': round(avg_sentence_length, 2),
        'paragraph_count': paragraph_count,
        'most_common': most_common,
        'unique_words': len(set(words))
    }

def print_results(stats):
    """Display results"""
    print("\n" + "="*50)
    print("TEXT ANALYSIS RESULTS")
    print("="*50)
    
    print(f"\nGeneral Statistics:")
    print(f"   Word Count: {stats['word_count']}")
    print(f"   Unique Words: {stats['unique_words']}")
    print(f"   Characters (with spaces): {stats['char_count']}")
    print(f"   Characters (no spaces): {stats['char_no_space']}")
    
    print(f"\nStructure:")
    print(f"   Sentence Count: {stats['sentence_count']}")
    print(f"   Paragraph Count: {stats['paragraph_count']}")
    print(f"   Avg. Sentence Length: {stats['avg_sentence_length']} words")
    
    print(f"\nMost Common Words:")
    for i, (word, count) in enumerate(stats['most_common'][:10], 1):
        print(f"   {i}. '{word}' - {count} times")
    
    print("\n" + "="*50)

def main():
    """Main program"""
    print("="*50)
    print("TEXT ANALYZER TOOL")
    print("="*50)
    print("\nEnter your text (press CTRL+D on empty line to finish):\n")
    
    # Get text input
    lines = []
    try:
        while True:
            line = input()
            lines.append(line)
    except EOFError:
        pass
    
    text = '\n'.join(lines)
    
    if not text.strip():
        print("\nNo text entered!")
        return
    
    # Analyze
    stats = analyze_text(text)
    
    # Display results
    print_results(stats)
    
    # Save to file option
    save = input("\nSave results to file? (y/n): ").lower()
    if save == 'y':
        filename = input("Filename (e.g., report.txt): ")
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(f"TEXT ANALYSIS REPORT\n")
            f.write(f"{'='*50}\n\n")
            f.write(f"Word Count: {stats['word_count']}\n")
            f.write(f"Sentence Count: {stats['sentence_count']}\n")
            f.write(f"Avg. Sentence Length: {stats['avg_sentence_length']}\n\n")
            f.write(f"Most Common Words:\n")
            for i, (word, count) in enumerate(stats['most_common'], 1):
                f.write(f"{i}. {word} - {count} times\n")
        print(f"Saved to '{filename}'!")

if __name__ == "__main__":
    main()
