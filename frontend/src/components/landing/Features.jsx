import React from 'react';
import { motion } from 'framer-motion';
import { Brain, MessageCircle, Clock } from 'lucide-react';

const Features = () => {
  const features = [
    {
      icon: <Brain size={32} className="text-blue-600" />,
      title: 'Emotional Memory',
      description:
        'EmpathyBot remembers your conversations, preferences, and emotional patterns to provide personalized support.',
      gradient: 'from-blue-500 to-purple-500'
    },
    {
      icon: <MessageCircle size={32} className="text-purple-600" />,
      title: 'Human-Like Tone',
      description:
        'Conversations feel natural and warm, creating a genuine connection that feels like talking to a close friend.',
      gradient: 'from-purple-500 to-pink-500'
    },
    {
      icon: <Clock size={32} className="text-green-600" />,
      title: 'Always There For You',
      description:
        'Available 24/7 whenever you need to talk, process emotions, or simply feel understood.',
      gradient: 'from-green-500 to-blue-500'
    },
  ];

  return (
    <section id="features" className="py-20 px-6 md:px-12 lg:px-24 bg-gradient-to-br from-purple-50 via-white to-blue-50 relative overflow-hidden">
      {/* Background Elements */}
      <div className="absolute top-0 left-0 w-72 h-72 bg-gradient-to-r from-blue-300/20 to-purple-300/20 rounded-full blur-3xl -translate-x-1/2 -translate-y-1/2"></div>
      <div className="absolute bottom-0 right-0 w-96 h-96 bg-gradient-to-r from-pink-300/20 to-yellow-300/20 rounded-full blur-3xl translate-x-1/2 translate-y-1/2"></div>
      
      <div className="container mx-auto relative z-10">
        <motion.div 
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8 }}
          className="text-center mb-16"
        >
          <h2 className="text-3xl md:text-4xl font-bold mb-4">
            <span className="bg-gradient-to-r from-blue-600 via-purple-600 to-pink-600 bg-clip-text text-transparent">
              What Makes It Special
            </span>
          </h2>
          <p className="text-lg text-slate-600 max-w-3xl mx-auto leading-relaxed">
            EmpathyBot combines advanced AI with emotional intelligence to create a uniquely
            supportive experience that feels genuinely caring.
          </p>
        </motion.div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-8 max-w-6xl mx-auto">
          {features.map((feature, index) => (
            <motion.div
              key={index}
              initial={{ opacity: 0, y: 40 }}
              whileInView={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.8, delay: index * 0.2 }}
              whileHover={{ y: -10, scale: 1.02 }}
              className="bg-gradient-to-br from-white via-blue-50/30 to-purple-50/30 backdrop-blur-sm rounded-2xl p-8 shadow-xl hover:shadow-2xl transition-all duration-300 border border-white/50 relative overflow-hidden group"
            >
              {/* Animated Background Gradient */}
              <div className={`absolute inset-0 bg-gradient-to-r ${feature.gradient} opacity-0 group-hover:opacity-5 transition-opacity duration-300`}></div>
              
              <motion.div 
                whileHover={{ scale: 1.1, rotate: 5 }}
                className={`w-16 h-16 bg-gradient-to-r ${feature.gradient} rounded-full flex items-center justify-center mb-6 shadow-lg relative z-10`}
              >
                <div className="text-white">{feature.icon}</div>
              </motion.div>
              
              <h3 className="text-xl font-bold text-slate-800 mb-3 relative z-10">
                {feature.title}
              </h3>
              <p className="text-slate-600 leading-relaxed relative z-10">{feature.description}</p>
              
              {/* Subtle Border Animation */}
              <div className="absolute inset-0 rounded-2xl border-2 border-transparent bg-gradient-to-r from-blue-500/20 via-purple-500/20 to-pink-500/20 opacity-0 group-hover:opacity-100 transition-opacity duration-300"></div>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  );
};

export default Features;
