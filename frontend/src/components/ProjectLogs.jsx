import React, { useState, useEffect } from 'react';
import { FileText, Activity, BarChart3, Clock, Plus, Edit, Trash2 } from 'lucide-react';

const ProjectLogs = () => {
  const [activeTab, setActiveTab] = useState('changes');
  const [changes, setChanges] = useState([]);
  const [stats, setStats] = useState({});
  const [summary, setSummary] = useState('');
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  const API_BASE = import.meta.env.VITE_API_URL || 'http://localhost:8000/api';

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    setLoading(true);
    try {
      const [changesRes, statsRes, summaryRes] = await Promise.all([
        fetch(`${API_BASE}/logs/changes?limit=100`),
        fetch(`${API_BASE}/logs/stats`),
        fetch(`${API_BASE}/logs/summary`)
      ]);

      if (changesRes.ok) {
        const changesData = await changesRes.json();
        setChanges(changesData.changes || []);
      }

      if (statsRes.ok) {
        const statsData = await statsRes.json();
        setStats({ ...statsData.project_stats, ...statsData.change_stats });
      }

      if (summaryRes.ok) {
        const summaryData = await summaryRes.json();
        setSummary(summaryData.summary || '');
      }

      setError(null);
    } catch (err) {
      setError('Failed to fetch project logs');
      console.error('Error fetching logs:', err);
    } finally {
      setLoading(false);
    }
  };

  const getChangeIcon = (changeType) => {
    switch (changeType) {
      case 'added': return <Plus className="w-4 h-4 text-green-500" />;
      case 'modified': return <Edit className="w-4 h-4 text-blue-500" />;
      case 'deleted': return <Trash2 className="w-4 h-4 text-red-500" />;
      default: return <FileText className="w-4 h-4 text-gray-500" />;
    }
  };

  const formatTimestamp = (timestamp) => {
    return new Date(timestamp).toLocaleString();
  };

  const formatBytes = (bytes) => {
    if (!bytes) return '0 B';
    const k = 1024;
    const sizes = ['B', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-purple-50 to-pink-50 p-6">
        <div className="max-w-6xl mx-auto">
          <div className="text-center py-12">
            <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-purple-600 mx-auto"></div>
            <p className="mt-4 text-gray-600">Loading project logs...</p>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-purple-50 to-pink-50 p-6">
      <div className="max-w-6xl mx-auto">
        {/* Header */}
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-gray-900 mb-2">Project Change Logs</h1>
          <p className="text-gray-600">Track all changes and updates in the EmpathyBot project</p>

          {error && (
            <div className="mt-4 p-4 bg-red-100 border border-red-300 rounded-lg text-red-700">
              {error}
            </div>
          )}
        </div>

        {/* Stats Cards */}
        <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
          <div className="bg-white rounded-lg p-6 shadow-md">
            <div className="flex items-center">
              <FileText className="w-8 h-8 text-blue-500" />
              <div className="ml-4">
                <p className="text-sm font-medium text-gray-600">Total Files</p>
                <p className="text-2xl font-bold text-gray-900">{stats.total_files || 0}</p>
              </div>
            </div>
          </div>

          <div className="bg-white rounded-lg p-6 shadow-md">
            <div className="flex items-center">
              <BarChart3 className="w-8 h-8 text-green-500" />
              <div className="ml-4">
                <p className="text-sm font-medium text-gray-600">Project Size</p>
                <p className="text-2xl font-bold text-gray-900">{formatBytes(stats.total_size)}</p>
              </div>
            </div>
          </div>

          <div className="bg-white rounded-lg p-6 shadow-md">
            <div className="flex items-center">
              <Activity className="w-8 h-8 text-purple-500" />
              <div className="ml-4">
                <p className="text-sm font-medium text-gray-600">Total Changes</p>
                <p className="text-2xl font-bold text-gray-900">{stats.total_changes || 0}</p>
              </div>
            </div>
          </div>

          <div className="bg-white rounded-lg p-6 shadow-md">
            <div className="flex items-center">
              <Clock className="w-8 h-8 text-orange-500" />
              <div className="ml-4">
                <p className="text-sm font-medium text-gray-600">Last Updated</p>
                <p className="text-sm font-bold text-gray-900">
                  {stats.last_updated ? formatTimestamp(stats.last_updated) : 'Never'}
                </p>
              </div>
            </div>
          </div>
        </div>

        {/* Tabs */}
        <div className="bg-white rounded-lg shadow-md">
          <div className="border-b border-gray-200">
            <nav className="-mb-px flex space-x-8 px-6">
              <button
                onClick={() => setActiveTab('changes')}
                className={`py-4 px-1 border-b-2 font-medium text-sm ${
                  activeTab === 'changes'
                    ? 'border-purple-500 text-purple-600'
                    : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
                }`}
              >
                Recent Changes
              </button>
              <button
                onClick={() => setActiveTab('summary')}
                className={`py-4 px-1 border-b-2 font-medium text-sm ${
                  activeTab === 'summary'
                    ? 'border-purple-500 text-purple-600'
                    : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
                }`}
              >
                Summary
              </button>
            </nav>
          </div>

          <div className="p-6">
            {/* Recent Changes Tab */}
            {activeTab === 'changes' && (
              <div>
                {changes.length === 0 ? (
                  <div className="text-center py-8">
                    <FileText className="w-12 h-12 text-gray-400 mx-auto mb-4" />
                    <p className="text-gray-500">No changes recorded yet</p>
                  </div>
                ) : (
                  <div className="space-y-4">
                    {changes.slice(-50).reverse().map((change, index) => (
                      <div key={index} className="flex items-start space-x-4 p-4 bg-gray-50 rounded-lg">
                        {getChangeIcon(change.change_type)}
                        <div className="flex-1 min-w-0">
                          <div className="flex items-center space-x-2">
                            <span className={`px-2 py-1 rounded-full text-xs font-medium ${
                              change.change_type === 'added' ? 'bg-green-100 text-green-800' :
                              change.change_type === 'modified' ? 'bg-blue-100 text-blue-800' :
                              'bg-red-100 text-red-800'
                            }`}>
                              {change.change_type.toUpperCase()}
                            </span>
                            <span className="text-sm text-gray-500">
                              {formatTimestamp(change.timestamp)}
                            </span>
                          </div>
                          <p className="text-sm font-medium text-gray-900 mt-1">
                            {change.file_path}
                          </p>
                          {change.diff_summary && (
                            <p className="text-sm text-gray-600 mt-1">
                              {change.diff_summary}
                            </p>
                          )}
                          {(change.old_size || change.new_size) && (
                            <div className="flex space-x-4 mt-2 text-xs text-gray-500">
                              {change.old_size && (
                                <span>Old: {formatBytes(change.old_size)}</span>
                              )}
                              {change.new_size && (
                                <span>New: {formatBytes(change.new_size)}</span>
                              )}
                            </div>
                          )}
                        </div>
                      </div>
                    ))}
                  </div>
                )}
              </div>
            )}

            {/* Summary Tab */}
            {activeTab === 'summary' && (
              <div>
                {summary ? (
                  <div className="prose max-w-none">
                    <pre className="whitespace-pre-wrap bg-gray-50 p-4 rounded-lg text-sm">
                      {summary}
                    </pre>
                  </div>
                ) : (
                  <div className="text-center py-8">
                    <FileText className="w-12 h-12 text-gray-400 mx-auto mb-4" />
                    <p className="text-gray-500">No summary available</p>
                  </div>
                )}
              </div>
            )}
          </div>
        </div>

        {/* Refresh Button */}
        <div className="mt-6 text-center">
          <button
            onClick={fetchData}
            disabled={loading}
            className="px-6 py-2 bg-purple-600 text-white rounded-lg hover:bg-purple-700 disabled:opacity-50 disabled:cursor-not-allowed"
          >
            {loading ? 'Refreshing...' : 'Refresh Logs'}
          </button>
        </div>
      </div>
    </div>
  );
};

export default ProjectLogs;