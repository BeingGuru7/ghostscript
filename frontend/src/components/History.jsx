import { useState, useEffect } from 'react';
import { getHistory } from '../services/api';
import MonacoEditor from '@monaco-editor/react';

export default function History({ isDark }) {
  const [snippets, setSnippets] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [selectedSnippet, setSelectedSnippet] = useState(null);

  useEffect(() => {
    loadHistory();
  }, []);

  const loadHistory = async () => {
    try {
      const data = await getHistory(50, 0);
      setSnippets(data.snippets);
    } catch (err) {
      setError(err.response?.data?.error || 'Failed to load history');
    } finally {
      setLoading(false);
    }
  };

  const formatDate = (dateString) => {
    return new Date(dateString).toLocaleString();
  };

  const getTypeColor = (type) => {
    switch (type) {
      case 'obfuscate': return 'bg-purple-100 text-purple-800 dark:bg-purple-900/30 dark:text-purple-400';
      case 'convert': return 'bg-green-100 text-green-800 dark:bg-green-900/30 dark:text-green-400';
      case 'fix-style': return 'bg-blue-100 text-blue-800 dark:bg-blue-900/30 dark:text-blue-400';
      default: return 'bg-gray-100 text-gray-800 dark:bg-gray-700 dark:text-gray-300';
    }
  };

  if (loading) {
    return (
      <div className="container mx-auto px-4 py-8">
        <div className="text-center text-gray-600 dark:text-gray-400">
          Loading history...
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="container mx-auto px-4 py-8">
        <div className="bg-red-50 dark:bg-red-900/20 border border-red-200 dark:border-red-800 rounded-lg p-6">
          <p className="text-red-600 dark:text-red-300">{error}</p>
        </div>
      </div>
    );
  }

  return (
    <div className="container mx-auto px-4 py-6">
      <div className="mb-6">
        <h1 className="text-3xl font-bold text-gray-900 dark:text-white mb-2">
          Transformation History
        </h1>
        <p className="text-gray-600 dark:text-gray-400">
          View your past code transformations ({snippets.length} total)
        </p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* History List */}
        <div className="lg:col-span-1 space-y-3 max-h-[calc(100vh-200px)] overflow-y-auto">
          {snippets.length === 0 ? (
            <div className="bg-white dark:bg-gray-800 rounded-lg p-6 text-center text-gray-500 dark:text-gray-400">
              No transformations yet. Start coding!
            </div>
          ) : (
            snippets.map((snippet, idx) => (
              <div
                key={idx}
                onClick={() => setSelectedSnippet(snippet)}
                className={`bg-white dark:bg-gray-800 rounded-lg p-4 cursor-pointer transition-all hover:shadow-lg border-2 ${
                  selectedSnippet === snippet
                    ? 'border-blue-500'
                    : 'border-transparent'
                }`}
              >
                <div className="flex items-center justify-between mb-2">
                  <span className={`px-2 py-1 rounded text-xs font-semibold ${getTypeColor(snippet.type)}`}>
                    {snippet.type}
                  </span>
                  <span className="text-xs text-gray-500 dark:text-gray-400">
                    {snippet.language}
                  </span>
                </div>
                <p className="text-sm text-gray-600 dark:text-gray-400 mb-2 truncate">
                  {snippet.original_code.substring(0, 60)}...
                </p>
                <p className="text-xs text-gray-500 dark:text-gray-500">
                  {formatDate(snippet.created_at)}
                </p>
              </div>
            ))
          )}
        </div>

        {/* Detail View */}
        <div className="lg:col-span-2">
          {selectedSnippet ? (
            <div className="bg-white dark:bg-gray-800 rounded-lg shadow-lg overflow-hidden">
              <div className="bg-gray-100 dark:bg-gray-700 px-4 py-3 border-b border-gray-200 dark:border-gray-600">
                <h2 className="font-semibold text-gray-900 dark:text-white">
                  Transformation Details
                </h2>
              </div>

              <div className="p-4 space-y-4">
                <div>
                  <h3 className="text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">
                    Original Code
                  </h3>
                  <div className="h-[250px] border border-gray-200 dark:border-gray-600 rounded overflow-hidden">
                    <MonacoEditor
                      height="100%"
                      language={selectedSnippet.language.split('→')[0]}
                      value={selectedSnippet.original_code}
                      theme={isDark ? 'vs-dark' : 'light'}
                      options={{
                        readOnly: true,
                        minimap: { enabled: false },
                        fontSize: 13,
                        scrollBeyondLastLine: false
                      }}
                    />
                  </div>
                </div>

                <div>
                  <h3 className="text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">
                    Transformed Code
                  </h3>
                  <div className="h-[250px] border border-gray-200 dark:border-gray-600 rounded overflow-hidden">
                    <MonacoEditor
                      height="100%"
                      language={selectedSnippet.language.includes('→') ? 'java' : selectedSnippet.language}
                      value={selectedSnippet.transformed_code}
                      theme={isDark ? 'vs-dark' : 'light'}
                      options={{
                        readOnly: true,
                        minimap: { enabled: false },
                        fontSize: 13,
                        scrollBeyondLastLine: false
                      }}
                    />
                  </div>
                </div>

                <div className="bg-gray-50 dark:bg-gray-700 p-4 rounded-lg">
                  <h3 className="text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">
                    Metadata
                  </h3>
                  <pre className="text-xs text-gray-600 dark:text-gray-400 overflow-x-auto">
                    {JSON.stringify(selectedSnippet.metadata, null, 2)}
                  </pre>
                </div>
              </div>
            </div>
          ) : (
            <div className="bg-white dark:bg-gray-800 rounded-lg shadow-lg p-12 flex items-center justify-center">
              <div className="text-center text-gray-500 dark:text-gray-400">
                <div className="text-6xl mb-4">📜</div>
                <p className="text-lg">Select a snippet to view details</p>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
