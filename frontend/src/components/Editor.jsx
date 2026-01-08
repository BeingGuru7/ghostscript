import { useState, useEffect } from 'react';
import MonacoEditor from '@monaco-editor/react';
import ResultPanel from './ResultPanel';
import { obfuscateCode, convertCode, fixStyle, getSupportedLanguages } from '../services/api';

const SAMPLE_CODE = {
  python: `def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

def average(numbers):
    total = sum(numbers)
    count = len(numbers)
    return total / count

# Test
print(fibonacci(10))
print(average([1, 2, 3, 4, 5]))`,
  
  java: `public class Calculator {
    public static int fibonacci(int n) {
        if (n <= 1) return n;
        return fibonacci(n-1) + fibonacci(n-2);
    }
    
    public static void main(String[] args) {
        System.out.println(fibonacci(10));
    }
}`,

  javascript: `function fibonacci(n) {
    if (n <= 1) return n;
    return fibonacci(n-1) + fibonacci(n-2);
}

function average(numbers) {
    const sum = numbers.reduce((a, b) => a + b, 0);
    return sum / numbers.length;
}

console.log(fibonacci(10));
console.log(average([1, 2, 3, 4, 5]));`,

  cpp: `#include <iostream>
using namespace std;

int fibonacci(int n) {
    if (n <= 1) return n;
    return fibonacci(n-1) + fibonacci(n-2);
}

int main() {
    cout << fibonacci(10) << endl;
    return 0;
}`,

  csharp: `using System;

class Program {
    static int Fibonacci(int n) {
        if (n <= 1) return n;
        return Fibonacci(n-1) + Fibonacci(n-2);
    }
    
    static void Main() {
        Console.WriteLine(Fibonacci(10));
    }
}`,

  go: `package main

import "fmt"

func fibonacci(n int) int {
    if n <= 1 {
        return n
    }
    return fibonacci(n-1) + fibonacci(n-2)
}

func main() {
    fmt.Println(fibonacci(10))
}`,

  ruby: `def fibonacci(n)
  return n if n <= 1
  fibonacci(n-1) + fibonacci(n-2)
end

def average(numbers)
  numbers.sum.to_f / numbers.length
end

puts fibonacci(10)
puts average([1, 2, 3, 4, 5])`,

  php: `<?php
function fibonacci($n) {
    if ($n <= 1) return $n;
    return fibonacci($n-1) + fibonacci($n-2);
}

echo fibonacci(10);
?>`
};

export default function Editor({ isDark }) {
  const [code, setCode] = useState(SAMPLE_CODE.python);
  const [language, setLanguage] = useState('python');
  const [targetLanguage, setTargetLanguage] = useState('java');
  const [languages, setLanguages] = useState([]);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  useEffect(() => {
    // Fetch supported languages
    getSupportedLanguages().then(data => {
      setLanguages(data.languages || []);
    }).catch(err => {
      console.error('Failed to fetch languages:', err);
      // Fallback to default languages
      setLanguages([
        { code: 'python', name: 'Python', icon: '🐍' },
        { code: 'java', name: 'Java', icon: '☕' },
        { code: 'javascript', name: 'JavaScript', icon: '📜' },
        { code: 'cpp', name: 'C++', icon: '⚡' },
        { code: 'csharp', name: 'C#', icon: '#️⃣' },
        { code: 'go', name: 'Go', icon: '🐹' },
        { code: 'ruby', name: 'Ruby', icon: '💎' },
        { code: 'php', name: 'PHP', icon: '🐘' }
      ]);
    });
  }, []);

  const handleTransform = async (type) => {
    setLoading(true);
    setError('');
    setResult(null);

    try {
      let response;
      
      switch (type) {
        case 'obfuscate':
          response = await obfuscateCode(code, language);
          setResult({
            type: 'Obfuscated',
            code: response.obfuscated,
            details: response.changes,
            score: response.similarity_score,
            language: language
          });
          break;
          
        case 'convert':
          response = await convertCode(code, language, targetLanguage);
          if (response.error) {
            setError(response.error);
            return;
          }
          setResult({
            type: `Converted ${language} → ${targetLanguage}`,
            code: response.converted,
            details: response.test_cases,
            language: targetLanguage
          });
          break;
          
        case 'fix-style':
          response = await fixStyle(code, language);
          setResult({
            type: 'Style Fixed',
            code: response.fixed,
            details: response.issues,
            changes: response.changes_count,
            language: language
          });
          break;
      }
    } catch (err) {
      setError(err.response?.data?.error || `Failed to ${type} code`);
    } finally {
      setLoading(false);
    }
  };

  const handleLanguageChange = (lang) => {
    setLanguage(lang);
    setCode(SAMPLE_CODE[lang] || '// Enter your code here');
    setResult(null);
  };

  return (
    <div className="container mx-auto px-4 py-6">
      <div className="mb-6">
        <h1 className="text-3xl font-bold text-gray-900 dark:text-white mb-2">
          Code Transformer
        </h1>
        <p className="text-gray-600 dark:text-gray-400">
          Obfuscate, convert, or fix your code style
        </p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Input Panel */}
        <div className="bg-white dark:bg-gray-800 rounded-lg shadow-lg overflow-hidden">
          <div className="bg-gray-100 dark:bg-gray-700 px-4 py-3 border-b border-gray-200 dark:border-gray-600">
            <div className="flex items-center justify-between flex-wrap gap-2">
              <h2 className="font-semibold text-gray-900 dark:text-white">
                Input Code
              </h2>
              <select
                value={language}
                onChange={(e) => handleLanguageChange(e.target.value)}
                className="px-3 py-1 border border-gray-300 dark:border-gray-600 rounded-md bg-white dark:bg-gray-800 text-gray-900 dark:text-white text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
              >
                {languages.map(lang => (
                  <option key={lang.code} value={lang.code}>
                    {lang.icon} {lang.name}
                  </option>
                ))}
              </select>
            </div>
          </div>

          <div className="h-[500px]">
            <MonacoEditor
              height="100%"
              language={language}
              value={code}
              onChange={setCode}
              theme={isDark ? 'vs-dark' : 'light'}
              options={{
                minimap: { enabled: false },
                fontSize: 14,
                lineNumbers: 'on',
                scrollBeyondLastLine: false,
                automaticLayout: true,
                tabSize: 4,
                wordWrap: 'on'
              }}
            />
          </div>

          <div className="p-4 bg-gray-50 dark:bg-gray-700 border-t border-gray-200 dark:border-gray-600">
            <div className="mb-3">
              <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                Convert to:
              </label>
              <select
                value={targetLanguage}
                onChange={(e) => setTargetLanguage(e.target.value)}
                className="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-md bg-white dark:bg-gray-800 text-gray-900 dark:text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
              >
                {languages.filter(l => l.code !== language).map(lang => (
                  <option key={lang.code} value={lang.code}>
                    {lang.icon} {lang.name}
                  </option>
                ))}
              </select>
            </div>
            
            <div className="flex gap-2 flex-wrap">
              <button
                onClick={() => handleTransform('obfuscate')}
                disabled={loading}
                className="flex-1 min-w-[120px] bg-purple-600 hover:bg-purple-700 text-white font-medium py-2 px-4 rounded-md transition-colors disabled:opacity-50"
              >
                🔒 Obfuscate
              </button>
              <button
                onClick={() => handleTransform('convert')}
                disabled={loading}
                className="flex-1 min-w-[120px] bg-green-600 hover:bg-green-700 text-white font-medium py-2 px-4 rounded-md transition-colors disabled:opacity-50"
              >
                🔄 Convert
              </button>
              <button
                onClick={() => handleTransform('fix-style')}
                disabled={loading}
                className="flex-1 min-w-[120px] bg-blue-600 hover:bg-blue-700 text-white font-medium py-2 px-4 rounded-md transition-colors disabled:opacity-50"
              >
                ✨ Fix Style
              </button>
            </div>
            {loading && (
              <div className="mt-2 text-sm text-gray-600 dark:text-gray-400 text-center">
                Processing... (Rate limit: 5/min)
              </div>
            )}
          </div>
        </div>

        {/* Output Panel */}
        <ResultPanel 
          result={result} 
          error={error} 
          isDark={isDark}
        />
      </div>
    </div>
  );
}
