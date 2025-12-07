import React, { useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { 
  Phone, 
  MessageCircle, 
  AlertTriangle, 
  Heart, 
  Shield, 
  ChevronDown,
  ChevronUp,
  ExternalLink
} from 'lucide-react';

const CrisisSafetyPanel = ({ isVisible, onClose, crisisData }) => {
  const [expandedSection, setExpandedSection] = useState('resources');

  const emergencyResources = [
    {
      id: 'suicide-prevention',
      name: 'National Suicide Prevention Lifeline',
      phone: '988',
      description: '24/7 crisis support',
      color: 'bg-red-500',
      icon: Phone
    },
    {
      id: 'crisis-text',
      name: 'Crisis Text Line',
      phone: 'Text HOME to 741741',
      description: 'Text-based crisis support',
      color: 'bg-blue-500',
      icon: MessageCircle
    },
    {
      id: 'emergency',
      name: 'Emergency Services',
      phone: '911',
      description: 'Immediate emergency help',
      color: 'bg-orange-500',
      icon: AlertTriangle
    }
  ];

  const copingStrategies = [
    {
      title: '5-4-3-2-1 Grounding',
      description: '5 things you see, 4 you touch, 3 you hear, 2 you smell, 1 you taste',
      icon: Shield,
      steps: [
        'Look around and name 5 things you can see',
        'Touch 4 different textures around you',
        'Listen for 3 distinct sounds',
        'Identify 2 scents you notice',
        'Name 1 thing you can taste'
      ]
    },
    {
      title: 'Box Breathing',
      description: 'Calm your nervous system with structured breathing',
      icon: Heart,
      steps: [
        'Breathe in for 4 counts',
        'Hold your breath for 4 counts',
        'Breathe out for 4 counts',
        'Hold empty for 4 counts',
        'Repeat 4-6 times'
      ]
    }
  ];

  const toggleSection = (section) => {
    setExpandedSection(expandedSection === section ? null : section);
  };

  if (!isVisible) return null;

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
          className="fixed inset-4 md:inset-10 bg-white rounded-3xl shadow-2xl overflow-hidden"
          onClick={(e) => e.stopPropagation()}
        >
          {/* Header */}
          <div className="crisis-alert p-6 text-center">
            <AlertTriangle className="w-12 h-12 text-crisis mx-auto mb-4" />
            <h2 className="text-2xl font-bold text-slate-900 mb-2">
              Crisis Support Resources
            </h2>
            <p className="text-slate-700">
              You're not alone. Help is available right now.
            </p>
          </div>

          <div className="flex-1 overflow-y-auto scrollbar-custom p-6 space-y-6">
            {/* Emergency Resources */}
            <div>
              <button
                onClick={() => toggleSection('resources')}
                className="flex items-center justify-between w-full p-4 bg-slate-50 rounded-xl hover:bg-slate-100 transition-colors"
              >
                <div className="flex items-center space-x-3">
                  <Phone className="w-6 h-6 text-red-600" />
                  <span className="text-lg font-semibold text-slate-900">
                    Immediate Help
                  </span>
                </div>
                {expandedSection === 'resources' ? 
                  <ChevronUp className="w-5 h-5 text-slate-600" /> : 
                  <ChevronDown className="w-5 h-5 text-slate-600" />
                }
              </button>

              <AnimatePresence>
                {expandedSection === 'resources' && (
                  <motion.div
                    initial={{ height: 0, opacity: 0 }}
                    animate={{ height: 'auto', opacity: 1 }}
                    exit={{ height: 0, opacity: 0 }}
                    className="overflow-hidden"
                  >
                    <div className="p-4 space-y-4">
                      {emergencyResources.map((resource) => {
                        const Icon = resource.icon;
                        return (
                          <motion.div
                            key={resource.id}
                            whileHover={{ scale: 1.02 }}
                            className="flex items-center p-4 bg-white rounded-xl shadow-lg border border-slate-100"
                          >
                            <div className={`p-3 rounded-full ${resource.color} mr-4`}>
                              <Icon className="w-6 h-6 text-white" />
                            </div>
                            <div className="flex-1">
                              <h4 className="font-semibold text-slate-900">
                                {resource.name}
                              </h4>
                              <p className="text-slate-600 text-sm mb-2">
                                {resource.description}
                              </p>
                              <a
                                href={`tel:${resource.phone.replace(/\D/g, '')}`}
                                className="inline-flex items-center text-lg font-bold text-primary hover:text-primary-dark"
                              >
                                {resource.phone}
                                <ExternalLink className="w-4 h-4 ml-2" />
                              </a>
                            </div>
                          </motion.div>
                        );
                      })}
                    </div>
                  </motion.div>
                )}
              </AnimatePresence>
            </div>

            {/* Coping Strategies */}
            <div>
              <button
                onClick={() => toggleSection('coping')}
                className="flex items-center justify-between w-full p-4 bg-slate-50 rounded-xl hover:bg-slate-100 transition-colors"
              >
                <div className="flex items-center space-x-3">
                  <Heart className="w-6 h-6 text-green-600" />
                  <span className="text-lg font-semibold text-slate-900">
                    Coping Techniques
                  </span>
                </div>
                {expandedSection === 'coping' ? 
                  <ChevronUp className="w-5 h-5 text-slate-600" /> : 
                  <ChevronDown className="w-5 h-5 text-slate-600" />
                }
              </button>

              <AnimatePresence>
                {expandedSection === 'coping' && (
                  <motion.div
                    initial={{ height: 0, opacity: 0 }}
                    animate={{ height: 'auto', opacity: 1 }}
                    exit={{ height: 0, opacity: 0 }}
                    className="overflow-hidden"
                  >
                    <div className="p-4 space-y-4">
                      {copingStrategies.map((strategy, index) => {
                        const Icon = strategy.icon;
                        return (
                          <div
                            key={index}
                            className="p-4 bg-gradient-calm rounded-xl border border-blue-100"
                          >
                            <div className="flex items-center mb-3">
                              <Icon className="w-6 h-6 text-blue-600 mr-3" />
                              <div>
                                <h4 className="font-semibold text-slate-900">
                                  {strategy.title}
                                </h4>
                                <p className="text-sm text-slate-600">
                                  {strategy.description}
                                </p>
                              </div>
                            </div>
                            <ul className="space-y-2">
                              {strategy.steps.map((step, stepIndex) => (
                                <li
                                  key={stepIndex}
                                  className="flex items-start text-sm text-slate-700"
                                >
                                  <span className="inline-block w-5 h-5 bg-blue-100 text-blue-600 rounded-full text-xs font-semibold mr-3 mt-0.5 flex items-center justify-center">
                                    {stepIndex + 1}
                                  </span>
                                  {step}
                                </li>
                              ))}
                            </ul>
                          </div>
                        );
                      })}
                    </div>
                  </motion.div>
                )}
              </AnimatePresence>
            </div>

            {/* Safety Reminders */}
            <div className="p-6 bg-gradient-to-r from-green-50 to-blue-50 rounded-xl border border-green-100">
              <h3 className="text-lg font-semibold text-slate-900 mb-3 flex items-center">
                <Shield className="w-6 h-6 text-green-600 mr-2" />
                Remember
              </h3>
              <ul className="space-y-2 text-slate-700">
                <li>• This feeling is temporary</li>
                <li>• You have survived difficult times before</li>
                <li>• There are people who want to help</li>
                <li>• Taking care of yourself is important</li>
              </ul>
            </div>
          </div>

          {/* Footer */}
          <div className="p-6 bg-slate-50 border-t border-slate-200">
            <div className="flex items-center justify-between">
              <p className="text-sm text-slate-600">
                Crisis support is available 24/7
              </p>
              <button
                onClick={onClose}
                className="px-6 py-2 bg-primary hover:bg-primary-dark text-white font-semibold rounded-xl transition-colors"
              >
                Continue Chat
              </button>
            </div>
          </div>
        </motion.div>
      </motion.div>
    </AnimatePresence>
  );
};

export default CrisisSafetyPanel;