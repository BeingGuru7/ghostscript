import MonacoEditor from '@monaco-editor/react';
import { useState } from 'react';

export default function ResultPanel({ result, error, isDark }) {
  const [copied, setCopied] = useState(false);

  const handleCopy = () => {
    if (result?.code) {
      navigator.clipboard.writeText(result.code);
      setCopied(true);
      setTimeout(() => setCopied(false), 2000);
    }
  };

  if (!result && !error) {
    return (
      <div className="bg-white dark:bg-gray-800 rounded-lg shadow-lg p-8 flex items-center justify-center">
        <div className="text-center text-gray-500 dark:text-gray-400">
          <div className="text-6xl mb-4">⚡</div>
          <p className="text-lg">Select a transformation to get started</p>
          <div className="mt-4 text-sm space-y-1">
            <p>🔒 <strong>Obfuscate:</strong> Rename variables & add complexity</p>
            <p>🔄 <strong>Convert:</strong> Any language to any language</p>
            <p>✨ <strong>Fix Style:</strong> Auto-format & fix issues</p>
          </div>
          <div className="mt-4 p-3 bg-blue-50 dark:bg-blue-900/20 rounded-lg">
            <p className="text-sm font-semibold text-blue-800 dark:text-blue-400">
              🌟 Now supporting 8+ languages!
            </p>
            <p className="text-xs text-blue-600 dark:text-blue-300 mt-1">
              Python • Java • JavaScript • C++ • C# • Go • Ruby • PHP
            </p>
          </div>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="bg-white dark:bg-gray-800 rounded-lg shadow-lg p-8">
        <div className="bg-red-50 dark:bg-red-900/20 border border-red-200 dark:border-red-800 rounded-lg p-6">
          <h3 className="text-red-800 dark:text-red-400 font-semibold mb-2">
            ❌ Error
          </h3>
          <p className="text-red-600 dark:text-red-300">{error}</p>
        </div>
      </div>
    );
  }

  return (
    <div className="bg-white dark:bg-gray-800 rounded-lg shadow-lg overflow-hidden">
      <div className="bg-gray-100 dark:bg-gray-700 px-4 py-3 border-b border-gray-200 dark:border-gray-600">
        <div className="flex items-center justify-between">
          <h2 className="font-semibold text-gray-900 dark:text-white">
            {result.type}
          </h2>
          <button
            onClick={handleCopy}
            className="px-3 py-1 bg-blue-600 hover:bg-blue-700 text-white text-sm rounded-md transition-colors"
          >
            {copied ? '✓ Copied!' : '📋 Copy'}
          </button>
        </div>
      </div>

      <div className="h-[400px]">
        <MonacoEditor
          height="100%"
          language={result.language || 'python'}
          value={result.code}
          theme={isDark ? 'vs-dark' : 'light'}
          options={{
            readOnly: true,
            minimap: { enabled: false },
            fontSize: 14,
            lineNumbers: 'on',
            scrollBeyondLastLine: false,
            automaticLayout: true,
            wordWrap: 'on'
          }}
        />
      </div>

      <div className="p-4 bg-gray-50 dark:bg-gray-700 border-t border-gray-200 dark:border-gray-600">
        <h3 className="font-semibold text-gray-900 dark:text-white mb-2">
          Changes & Analysis
        </h3>
        
        {result.score !== undefined && (
          <div className="mb-3 p-3 bg-blue-50 dark:bg-blue-900/20 rounded-md">
            <p className="text-sm text-gray-700 dark:text-gray-300">
              <strong>Similarity Score:</strong> {result.score} 
              <span className="text-xs ml-2">(0 = identical, 1 = completely different)</span>
            </p>
          </div>
        )}

        {result.changes !== undefined && (
          <div className="mb-3 p-3 bg-green-50 dark:bg-green-900/20 rounded-md">
            <p className="text-sm text-gray-700 dark:text-gray-300">
              <strong>Changes Made:</strong> {result.changes}
            </p>
          </div>
        )}

        <div className="space-y-1 max-h-[150px] overflow-y-auto">
          {result.details?.map((detail, idx) => (
            <div
              key={idx}
              className="text-sm text-gray-600 dark:text-gray-400 py-1 px-2 bg-white dark:bg-gray-800 rounded"
            >
              • {detail}
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
