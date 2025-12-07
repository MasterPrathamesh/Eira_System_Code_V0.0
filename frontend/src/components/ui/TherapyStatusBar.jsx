import React from 'react';
import { motion } from 'framer-motion';
import { Brain, Heart, Shield, AlertTriangle } from 'lucide-react';

const TherapyStatusBar = ({ 
  therapyMode = false, 
  currentModality = null, 
  crisisLevel = 0, 
  sessionCount = 0 
}) => {
  const getModalityInfo = (modality) => {
    const modalities = {
      'cbt': { name: 'CBT Session', icon: Brain, color: 'text-blue-600', bg: 'bg-blue-50' },
      'dbt': { name: 'DBT Skills', icon: Heart, color: 'text-pink-600', bg: 'bg-pink-50' },
      'mindfulness': { name: 'Mindfulness', icon: Shield, color: 'text-green-600', bg: 'bg-green-50' },
      'crisis': { name: 'Crisis Support', icon: AlertTriangle, color: 'text-red-600', bg: 'bg-red-50' },
      'humanistic': { name: 'Supportive Chat', icon: Heart, color: 'text-purple-600', bg: 'bg-purple-50' }
    };
    return modalities[modality] || modalities['humanistic'];
  };

  const getCrisisColor = (level) => {
    if (level >= 4) return 'text-red-600 bg-red-50 border-red-200';
    if (level >= 3) return 'text-orange-600 bg-orange-50 border-orange-200';
    if (level >= 2) return 'text-yellow-600 bg-yellow-50 border-yellow-200';
    return 'text-green-600 bg-green-50 border-green-200';
  };

  if (!therapyMode && crisisLevel < 2) return null;

  const modalityInfo = getModalityInfo(currentModality);
  const Icon = modalityInfo.icon;

  return (
    <motion.div
      initial={{ opacity: 0, y: -20 }}
      animate={{ opacity: 1, y: 0 }}
      className="fixed top-0 left-0 right-0 z-50 glass border-b border-white/25"
    >
      <div className="max-w-4xl mx-auto px-4 py-3">
        <div className="flex items-center justify-between">
          {/* Therapy Mode Indicator */}
          <div className="flex items-center space-x-3">
            <div className={`p-2 rounded-xl ${modalityInfo.bg}`}>
              <Icon className={`w-5 h-5 ${modalityInfo.color}`} />
            </div>
            <div>
              <div className="flex items-center space-x-2">
                <span className="text-sm font-semibold text-slate-800">
                  {modalityInfo.name}
                </span>
                {therapyMode && (
                  <div className="therapy-indicator w-2 h-2 bg-primary rounded-full"></div>
                )}
              </div>
              {sessionCount > 0 && (
                <p className="text-xs text-slate-600">
                  Session #{sessionCount}
                </p>
              )}
            </div>
          </div>

          {/* Crisis Level Indicator */}
          {crisisLevel >= 2 && (
            <motion.div
              animate={{ scale: [1, 1.05, 1] }}
              transition={{ duration: 2, repeat: Infinity }}
              className={`px-3 py-1 rounded-full text-xs font-medium border ${getCrisisColor(crisisLevel)}`}
            >
              {crisisLevel >= 4 ? '🔴 High Alert' : 
               crisisLevel >= 3 ? '🟡 Elevated' : 
               '🟢 Stable'}
            </motion.div>
          )}
        </div>

        {/* Progress Bar for Session */}
        {therapyMode && (
          <motion.div
            className="mt-2 h-1 bg-slate-200 rounded-full overflow-hidden"
            initial={{ width: 0 }}
            animate={{ width: '100%' }}
          >
            <motion.div
              className="h-full bg-gradient-to-r from-primary to-primary-light rounded-full"
              initial={{ width: '0%' }}
              animate={{ width: '100%' }}
              transition={{ duration: 3, ease: 'easeOut' }}
            />
          </motion.div>
        )}
      </div>
    </motion.div>
  );
};

export default TherapyStatusBar;