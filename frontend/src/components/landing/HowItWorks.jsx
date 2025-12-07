import { MessageSquare, Heart, Smile } from 'lucide-react';
import { motion } from 'framer-motion';

const HowItWorks = () => {
  const steps = [
    {
      icon: <MessageSquare size={32} className="text-blue-600" />,
      title: 'Say anything.',
      description: 'Share your thoughts, feelings, and experiences without fear of judgment.',
      gradient: 'from-blue-500 to-purple-500'
    },
    {
      icon: <Heart size={32} className="text-purple-600" />,
      title: 'Be understood.',
      description: 'Experience the comfort of being truly heard and emotionally supported.',
      gradient: 'from-purple-500 to-pink-500'
    },
    {
      icon: <Smile size={32} className="text-green-600" />,
      title: 'Feel better.',
      description: "Process your emotions and gain clarity with a companion who's always there.",
      gradient: 'from-green-500 to-blue-500'
    },
  ];

  return (
    <section id="how-it-works" className="py-20 px-6 md:px-12 lg:px-24 bg-gradient-to-br from-green-50 via-blue-50 to-purple-50 relative overflow-hidden">
      {/* Background Elements */}
      <div className="absolute top-0 right-0 w-80 h-80 bg-gradient-to-r from-green-300/20 to-blue-300/20 rounded-full blur-3xl -translate-y-1/2 translate-x-1/2"></div>
      <div className="absolute bottom-0 left-0 w-64 h-64 bg-gradient-to-r from-purple-300/20 to-pink-300/20 rounded-full blur-3xl translate-y-1/2 -translate-x-1/2"></div>
      
      <div className="container mx-auto relative z-10">
        <motion.div 
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8 }}
          className="text-center mb-16"
        >
          <h2 className="text-3xl md:text-4xl font-bold mb-4">
            <span className="bg-gradient-to-r from-green-600 via-blue-600 to-purple-600 bg-clip-text text-transparent">
              How It Works
            </span>
          </h2>
          <p className="text-lg text-slate-600 max-w-2xl mx-auto leading-relaxed">
            EmpathyBot makes emotional connection simple and accessible whenever you need it.
          </p>
        </motion.div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-8 max-w-5xl mx-auto">
          {steps.map((step, index) => (
            <motion.div
              key={index}
              initial={{ opacity: 0, y: 40 }}
              whileInView={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.8, delay: index * 0.2 }}
              whileHover={{ y: -10, scale: 1.02 }}
              className="bg-gradient-to-br from-white via-green-50/30 to-blue-50/30 backdrop-blur-sm rounded-2xl p-8 shadow-xl hover:shadow-2xl transition-all duration-300 text-center border border-white/50 relative overflow-hidden group"
            >
              {/* Animated Background Gradient */}
              <div className={`absolute inset-0 bg-gradient-to-r ${step.gradient} opacity-0 group-hover:opacity-5 transition-opacity duration-300`}></div>
              
              <motion.div 
                whileHover={{ scale: 1.1, rotate: 5 }}
                className={`w-16 h-16 bg-gradient-to-r ${step.gradient} rounded-full flex items-center justify-center mx-auto mb-6 shadow-lg relative z-10`}
              >
                <div className="text-white">{step.icon}</div>
              </motion.div>
              
              <h3 className="text-xl font-bold text-slate-800 mb-3 relative z-10">{step.title}</h3>
              <p className="text-slate-600 leading-relaxed relative z-10">{step.description}</p>
              
              {/* Subtle Border Animation */}
              <div className="absolute inset-0 rounded-2xl border-2 border-transparent bg-gradient-to-r from-green-500/20 via-blue-500/20 to-purple-500/20 opacity-0 group-hover:opacity-100 transition-opacity duration-300"></div>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  );
};

export default HowItWorks;
