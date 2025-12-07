import { ArrowRight } from 'lucide-react';
import { Link } from 'react-router-dom';
import { motion } from 'framer-motion';

const Footer = () => {
  return (
    <footer className="py-20 px-6 md:px-12 lg:px-24 bg-gradient-to-br from-blue-50 via-purple-50 to-pink-50 relative overflow-hidden">
      {/* Background Elements */}
      <div className="absolute top-0 left-0 w-64 h-64 bg-gradient-to-r from-blue-300/20 to-purple-300/20 rounded-full blur-3xl -translate-x-1/2 -translate-y-1/2"></div>
      <div className="absolute bottom-0 right-0 w-80 h-80 bg-gradient-to-r from-pink-300/20 to-yellow-300/20 rounded-full blur-3xl translate-x-1/2 translate-y-1/2"></div>
      
      <div className="container mx-auto relative z-10">
        <motion.div 
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8 }}
          className="max-w-4xl mx-auto text-center mb-16"
        >
          <h2 className="text-3xl md:text-4xl font-bold mb-6">
            <span className="bg-gradient-to-r from-blue-600 via-purple-600 to-pink-600 bg-clip-text text-transparent">
              Talk to your AI best friend now.
            </span>
          </h2>
          <p className="text-lg text-slate-600 mb-8 leading-relaxed">
            Experience the comfort of being truly understood, whenever you need it.
          </p>
          <Link to={'/signup'}>
            <motion.button
              whileHover={{ 
                scale: 1.05,
                boxShadow: "0 10px 30px rgba(99, 102, 241, 0.3)"
              }}
              whileTap={{ scale: 0.95 }}
              transition={{ type: 'spring', stiffness: 400, damping: 17 }}
              className="bg-gradient-to-r from-blue-500 via-purple-500 to-pink-500 hover:from-blue-600 hover:via-purple-600 hover:to-pink-600 text-white text-lg font-semibold py-4 px-10 rounded-full shadow-xl flex items-center mx-auto transition-all duration-300"
            >
              Try EmpathyBot Free
              <ArrowRight className="ml-2" size={20} />
            </motion.button>
          </Link>
        </motion.div>

        <div className="border-t border-gradient-to-r from-blue-200 via-purple-200 to-pink-200 pt-8">
          <div className="flex flex-col md:flex-row justify-between items-center">
            <div className="mb-4 md:mb-0">
              <span className="bg-gradient-to-r from-blue-600 via-purple-600 to-pink-600 bg-clip-text text-transparent font-bold text-xl">EmpathyBot</span>
            </div>
            <div className="flex flex-col md:flex-row items-center space-y-4 md:space-y-0 md:space-x-8">
              <a href="policy" className="text-slate-600 hover:text-blue-600 transition-all duration-300 font-medium hover:scale-105">
                Privacy Policy
              </a>
              <a
                href="https://linktr.ee/athams"
                className="text-slate-600 hover:text-purple-600 transition-all duration-300 font-medium hover:scale-105"
              >
                Contact Us
              </a>
              <a
                href="https://github.com/PrathamPaleriya/empathy-bot"
                target="_blank"
                className="text-slate-600 hover:text-pink-600 transition-all duration-300 font-medium hover:scale-105"
              >
                Github
              </a>
              <a
                href="https://www.linkedin.com/in/prathampaleriya/"
                target="_blank"
                className="text-slate-600 hover:text-green-600 transition-all duration-300 font-medium hover:scale-105"
              >
                LinkedIn
              </a>
            </div>
          </div>
          <div className="flex items-center flex-col md:flex-row md:justify-between">
            <div className="text-center mt-8 text-slate-500 text-sm">
              &copy; {new Date().getFullYear()} Athams. All rights reserved.
            </div>
            <div className="hover:underline text-center mt-8 text-slate-500 text-sm hover:text-blue-600 transition-colors">
              By Athams.
            </div>
          </div>
        </div>
      </div>
    </footer>
  );
};

export default Footer;
