import React, { useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import {
  TrendingUp,
  Calendar,
  Award,
  Brain,
  Heart,
  Target,
  Activity,
  BarChart3,
  X,
  ChevronRight
} from 'lucide-react';
import { useAppContext } from '../../context/MainContext';

const TherapyDashboard = ({ isOpen, onClose }) => {
  const { therapyState, therapyActions } = useAppContext();
  const [activeTab, setActiveTab] = useState('overview');

  const tabs = [
    { id: 'overview', label: 'Overview', icon: BarChart3 },
    { id: 'progress', label: 'Progress', icon: TrendingUp },
    { id: 'skills', label: 'Skills', icon: Brain },
    { id: 'goals', label: 'Goals', icon: Target }
  ];

  const StatCard = ({ title, value, subtitle, icon: Icon, color = 'primary', trend }) => (
    <motion.div
      whileHover={{ scale: 1.02 }}
      className="bg-gradient-to-br from-white to-blue-50/50 rounded-xl p-6 shadow-xl border border-blue-200/50 hover:shadow-2xl transition-all duration-300"
    >
      <div className="flex items-start justify-between">
        <div>
          <p className="text-slate-600 text-sm font-medium">{title}</p>
          <p className="text-2xl font-bold text-slate-900 mt-1">{value}</p>
          {subtitle && <p className="text-slate-500 text-sm mt-1">{subtitle}</p>}
          {trend && (
            <div className="flex items-center mt-2">
              <TrendingUp className="w-4 h-4 text-green-600 mr-1" />
              <span className="text-green-600 text-sm font-medium">{trend}</span>
            </div>
          )}
        </div>
        <div className={`p-3 rounded-xl bg-${color}/10`}>
          <Icon className={`w-6 h-6 text-${color}`} />
        </div>
      </div>
    </motion.div>
  );

  const MoodChart = () => {
    const { moodTrend } = therapyState.progressData;
    const maxValue = Math.max(...moodTrend.map(entry => entry.value), 10);

    return (
      <div className="bg-gradient-to-br from-white to-blue-50/50 rounded-xl p-6 shadow-xl border border-blue-200/50 hover:shadow-2xl transition-all duration-300">
        <h3 className="text-lg font-semibold text-slate-900 mb-4">Mood Trend</h3>
        <div className="h-32 flex items-end space-x-2">
          {moodTrend.slice(-14).map((entry, index) => (
            <motion.div
              key={index}
              initial={{ height: 0 }}
              animate={{ height: `${(entry.value / maxValue) * 100}%` }}
              transition={{ delay: index * 0.1 }}
              className="flex-1 bg-gradient-to-t from-primary to-primary-light rounded-t min-h-1"
            />
          ))}
        </div>
        <div className="flex justify-between mt-2 text-xs text-slate-500">
          <span>2 weeks ago</span>
          <span>Today</span>
        </div>
      </div>
    );
  };

  const SkillsGrid = () => {
    const { skillsLearned } = therapyState.progressData;
    const skillCategories = {
      'Mindfulness': ['Deep Breathing', 'Body Scan', '5-4-3-2-1 Grounding'],
      'Cognitive': ['Thought Records', 'Cognitive Restructuring', 'Evidence Examination'],
      'Behavioral': ['Activity Scheduling', 'Behavioral Experiments', 'Exposure Practice'],
      'Emotional': ['Emotion Regulation', 'Distress Tolerance', 'Opposite Action']
    };

    return (
      <div className="space-y-6">
        {Object.entries(skillCategories).map(([category, skills]) => (
          <div key={category} className="bg-gradient-to-br from-white to-blue-50/50 rounded-xl p-6 shadow-xl border border-blue-200/50 hover:shadow-2xl transition-all duration-300">
            <h3 className="text-lg font-semibold text-slate-900 mb-4">{category} Skills</h3>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
              {skills.map((skill, index) => {
                const isLearned = skillsLearned.includes(skill);
                return (
                  <motion.div
                    key={skill}
                    initial={{ opacity: 0, x: -20 }}
                    animate={{ opacity: 1, x: 0 }}
                    transition={{ delay: index * 0.1 }}
                    className={`p-3 rounded-lg border-2 transition-all ${
                      isLearned
                        ? 'border-green-200 bg-green-50 text-green-800'
                        : 'border-slate-200 bg-slate-50 text-slate-600'
                    }`}
                  >
                    <div className="flex items-center justify-between">
                      <span className="font-medium">{skill}</span>
                      {isLearned && (
                        <Award className="w-5 h-5 text-green-600" />
                      )}
                    </div>
                  </motion.div>
                );
              })}
            </div>
          </div>
        ))}
      </div>
    );
  };

  const GoalsSection = () => {
    const [goals, setGoals] = useState([
      { id: 1, title: 'Practice mindfulness daily', progress: 75, target: '21 days' },
      { id: 2, title: 'Complete thought records', progress: 40, target: '10 records' },
      { id: 3, title: 'Attend therapy sessions', progress: 90, target: '8 sessions' }
    ]);

    return (
      <div className="space-y-4">
        {goals.map((goal) => (
          <motion.div
            key={goal.id}
            whileHover={{ scale: 1.01 }}
            className="bg-gradient-to-br from-white to-blue-50/50 rounded-xl p-6 shadow-xl border border-blue-200/50 hover:shadow-2xl transition-all duration-300"
          >
            <div className="flex items-center justify-between mb-3">
              <h3 className="text-lg font-semibold text-slate-900">{goal.title}</h3>
              <span className="text-sm text-slate-500">{goal.target}</span>
            </div>
            <div className="w-full bg-slate-200 rounded-full h-2">
              <motion.div
                initial={{ width: 0 }}
                animate={{ width: `${goal.progress}%` }}
                transition={{ duration: 1, ease: 'easeOut' }}
                className="bg-gradient-to-r from-primary to-primary-light h-2 rounded-full"
              />
            </div>
            <div className="flex items-center justify-between mt-2">
              <span className="text-sm text-slate-600">{goal.progress}% complete</span>
              <ChevronRight className="w-4 h-4 text-slate-400" />
            </div>
          </motion.div>
        ))}
      </div>
    );
  };

  const renderTabContent = () => {
    switch (activeTab) {
      case 'overview':
        return (
          <div className="space-y-6">
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
              <StatCard
                title="Total Sessions"
                value={therapyState.sessionCount}
                subtitle="Therapy sessions completed"
                icon={Calendar}
                color="primary"
              />
              <StatCard
                title="Current Streak"
                value={`${therapyState.progressData.currentStreak} days`}
                subtitle="Consecutive active days"
                icon={Activity}
                color="green-600"
                trend="+2 this week"
              />
              <StatCard
                title="Skills Learned"
                value={therapyState.progressData.skillsLearned.length}
                subtitle="Coping techniques mastered"
                icon={Brain}
                color="purple-600"
              />
              <StatCard
                title="Wellness Score"
                value="7.2/10"
                subtitle="Based on recent mood entries"
                icon={Heart}
                color="pink-600"
                trend="+1.2 this month"
              />
            </div>
            <MoodChart />
          </div>
        );
      case 'progress':
        return <MoodChart />;
      case 'skills':
        return <SkillsGrid />;
      case 'goals':
        return <GoalsSection />;
      default:
        return null;
    }
  };

  if (!isOpen) return null;

  return (
    <AnimatePresence>
      <motion.div
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        exit={{ opacity: 0 }}
        className="fixed inset-0 z-50 bg-black/50 backdrop-blur-sm"
        onClick={onClose}
      >
        <motion.div
          initial={{ scale: 0.9, opacity: 0 }}
          animate={{ scale: 1, opacity: 1 }}
          exit={{ scale: 0.9, opacity: 0 }}
          className="fixed inset-4 md:inset-8 bg-slate-50 rounded-3xl shadow-2xl overflow-hidden"
          onClick={(e) => e.stopPropagation()}
        >
          {/* Header */}
          <div className="bg-white border-b border-slate-200 p-6">
            <div className="flex items-center justify-between">
              <div>
                <h1 className="text-2xl font-bold text-slate-900">Therapy Dashboard</h1>
                <p className="text-slate-600 mt-1">Track your mental health journey</p>
              </div>
              <button
                onClick={onClose}
                className="p-2 hover:bg-slate-100 rounded-full transition-colors"
              >
                <X className="w-6 h-6 text-slate-600" />
              </button>
            </div>

            {/* Tabs */}
            <div className="flex space-x-1 mt-6 bg-slate-100 rounded-xl p-1">
              {tabs.map((tab) => {
                const Icon = tab.icon;
                return (
                  <button
                    key={tab.id}
                    onClick={() => setActiveTab(tab.id)}
                    className={`flex-1 flex items-center justify-center space-x-2 py-2 px-4 rounded-lg font-medium transition-all ${
                      activeTab === tab.id
                        ? 'bg-white text-primary shadow-lg'
                        : 'text-slate-600 hover:text-slate-900'
                    }`}
                  >
                    <Icon className="w-4 h-4" />
                    <span>{tab.label}</span>
                  </button>
                );
              })}
            </div>
          </div>

          {/* Content */}
          <div className="flex-1 overflow-y-auto scrollbar-custom p-6">
            <AnimatePresence mode="wait">
              <motion.div
                key={activeTab}
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                exit={{ opacity: 0, y: -20 }}
                transition={{ duration: 0.2 }}
              >
                {renderTabContent()}
              </motion.div>
            </AnimatePresence>
          </div>
        </motion.div>
      </motion.div>
    </AnimatePresence>
  );
};

export default TherapyDashboard;