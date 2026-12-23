
import { motion } from "motion/react";

import {
  Activity,
  ArrowRight,
  ArrowUpRight,
  BrainCircuit,
  Database,
  ShieldCheck,
  Sparkles,
  Target,
  Users,
  Zap,
} from "lucide-react";

import "./App.css";
import PredictionStudio from "./PredictionStudio";
import ContactSection from "./ContactSection";

// ==========================================
// PROJECT FEATURES
// ==========================================

const features = [
  {
    icon: Database,
    number: "01",
    title: "Explore workforce data",
    text: "Clean, understand and discover meaningful patterns hidden inside employee data.",
    tag: "DATA INTELLIGENCE",
  },
  {
    icon: BrainCircuit,
    number: "02",
    title: "Machine learning",
    text: "Build and evaluate classification models to study employee attrition patterns.",
    tag: "PREDICTIVE ANALYTICS",
  },
  {
    icon: ShieldCheck,
    number: "03",
    title: "Explainable insights",
    text: "Understand model predictions, important features and their limitations.",
    tag: "RESPONSIBLE AI",
  },
];

// Decorative chart bars for the hero preview
const bars = [36, 58, 44, 73, 52, 88, 64, 96, 69, 82, 55, 100];


// ==========================================
// MAIN APPLICATION
// ==========================================

export default function App() {
  return (
    <main className="app-shell">

      <div className="ambient ambient-one" />
      <div className="ambient ambient-two" />
      <div className="grid-overlay" />


      {/* ==================================
          NAVIGATION
      ================================== */}

      <header className="navbar">

        <a href="#home" className="brand">

          <span className="brand-icon">
            <Activity size={22} />
          </span>

          <span>
            PeoplePulse<span className="brand-ai"> AI</span>
            <small>WORKFORCE INTELLIGENCE</small>
          </span>

        </a>


        <nav className="nav-links">

          <a href="#home">Home</a>

          <a href="#features">Capabilities</a>

          <a href="#prediction">Prediction</a>

          <a href="#workflow">How it works</a>

          <a href="#contact">Contact</a>

        </nav>


        <a href="#workflow" className="nav-cta">

          Explore project

          <ArrowUpRight size={16} />

        </a>

      </header>


      {/* ==================================
          HERO SECTION
      ================================== */}

      <section className="hero container" id="home">

        <div className="hero-copy">

          <motion.div
            className="eyebrow"
            initial={{ opacity: 0, y: 15 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.7 }}
          >

            <span className="live-dot" />

            INTRODUCING PEOPLEPULSE AI

            <Sparkles size={14} />

          </motion.div>


          <motion.h1
            initial={{ opacity: 0, y: 35 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.9, delay: 0.12 }}
          >

            Understand people.

            <br />

            <span>Discover patterns.</span>

            <br />

            Predict with

            <br className="mobile-break" />

            <span className="gradient-text">
              {" "}intelligence.
            </span>

          </motion.h1>


          <motion.p
            className="hero-description"
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.8, delay: 0.3 }}
          >

            Explore the power of Machine Learning through an
            interactive employee attrition prediction experience.
            Transform workforce data into meaningful,
            explainable insights.

          </motion.p>


          <motion.div
            className="hero-actions"
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.8, delay: 0.45 }}
          >

            <a href="#prediction" className="button-primary">

              Try Prediction Studio

              <ArrowUpRight size={18} />

            </a>


            <a href="#features" className="button-secondary">

              Explore capabilities

              <ArrowRight size={17} />

            </a>

          </motion.div>


          <motion.div
            className="trust-note"
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ delay: 0.8 }}
          >

            <ShieldCheck size={17} />

            <span>
              Built for explainable and responsible ML exploration
            </span>

          </motion.div>

        </div>


        {/* ==================================
            ANIMATED DASHBOARD PREVIEW
        ================================== */}

        <motion.div
          className="hero-visual"
          initial={{ opacity: 0, scale: 0.85, x: 35 }}
          animate={{ opacity: 1, scale: 1, x: 0 }}
          transition={{ duration: 1, delay: 0.25 }}
        >

          <div className="orbit orbit-one" />

          <div className="orbit orbit-two" />


          <motion.div
            className="float-card float-top"
            animate={{ y: [0, -12, 0] }}
            transition={{ duration: 5, repeat: Infinity }}
          >

            <div className="float-icon purple-icon">
              <BrainCircuit size={21} />
            </div>

            <div>
              <small>INTELLIGENCE ENGINE</small>
              <strong>Machine Learning</strong>
            </div>

            <span className="float-status">AI</span>

          </motion.div>


          <motion.div
            className="dashboard-card"
            animate={{ y: [0, 8, 0] }}
            transition={{ duration: 6, repeat: Infinity }}
          >

            <div className="dashboard-header">

              <div>

                <div className="dashboard-label">

                  <span className="live-dot" />

                  CONCEPT PREVIEW

                </div>

                <h3>Workforce Insights</h3>

              </div>

              <div className="dashboard-menu">•••</div>

            </div>


            <div className="overview-row">

              <div className="overview-box">

                <span>DATA ANALYTICS</span>

                <strong>
                  <Database size={17} />
                  EDA
                </strong>

                <small>Explore employee patterns</small>

              </div>


              <div className="overview-box">

                <span>ML PIPELINE</span>

                <strong>
                  <BrainCircuit size={17} />
                  ML
                </strong>

                <small>Predictive model workflow</small>

              </div>

            </div>


            <div className="chart-heading">

              <div>

                <span>WORKFORCE DATA</span>

                <h4>Pattern visualization</h4>

              </div>

              <span className="chart-period">
                ILLUSTRATIVE
              </span>

            </div>


            <div className="chart-area">

              <div className="chart-guides">

                <span />
                <span />
                <span />
                <span />

              </div>


              <div className="chart-bars">

                {bars.map((height, index) => (

                  <motion.div
                    className="chart-bar"
                    key={index}
                    initial={{ height: 0 }}
                    animate={{ height: `${height}%` }}
                    transition={{
                      duration: 1,
                      delay: 0.7 + index * 0.06,
                      ease: "easeOut",
                    }}
                  />

                ))}

              </div>

            </div>


            <div className="chart-footer">

              <span>DATA EXPLORATION</span>

              <span>VISUAL DEMONSTRATION</span>

            </div>


            <div className="model-status">

              <div className="status-icon">
                <Zap size={18} />
              </div>

              <div>

                <strong>Prediction Studio</strong>

                <small>Interactive ML prediction experience</small>

              </div>

              <span className="status-pill">
                READY
              </span>

            </div>

          </motion.div>


          <motion.div
            className="float-card float-bottom"
            animate={{ y: [0, 12, 0] }}
            transition={{ duration: 4.5, repeat: Infinity }}
          >

            <div className="float-icon cyan-icon">
              <Target size={21} />
            </div>

            <div>

              <small>PROJECT FOCUS</small>

              <strong>Predictive Analytics</strong>

            </div>

          </motion.div>

        </motion.div>

      </section>


      {/* ==================================
          FEATURE STRIP
      ================================== */}

      <section className="feature-strip container">

        <div>
          <Database size={18} />
          DATA DISCOVERY
        </div>

        <span>✦</span>

        <div>
          <BrainCircuit size={18} />
          MACHINE LEARNING
        </div>

        <span>✦</span>

        <div>
          <Activity size={18} />
          DATA VISUALIZATION
        </div>

        <span>✦</span>

        <div>
          <ShieldCheck size={18} />
          EXPLAINABLE AI
        </div>

      </section>


      {/* ==================================
          CAPABILITIES
      ================================== */}

      <section className="features-section container" id="features">

        <motion.div
          className="section-heading"
          initial={{ opacity: 0, y: 25 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          transition={{ duration: 0.7 }}
        >

          <span className="section-kicker">
            WHAT POWERS THE PROJECT
          </span>

          <h2>

            More than data.

            <br />

            <span className="gradient-text">
              A smarter perspective.
            </span>

          </h2>

          <p>
            From understanding raw information to exploring machine
            learning predictions, every stage has a purpose.
          </p>

        </motion.div>


        <div className="feature-grid">

          {features.map((feature, index) => {

            const Icon = feature.icon;

            return (

              <motion.article
                className="feature-card"
                key={feature.number}
                initial={{ opacity: 0, y: 35 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true }}
                transition={{
                  duration: 0.6,
                  delay: index * 0.15,
                }}
                whileHover={{
                  y: -8,
                  scale: 1.015,
                }}
              >

                <div className="feature-card-top">

                  <div className="feature-icon">
                    <Icon size={23} />
                  </div>

                  <span>{feature.number}</span>

                </div>


                <span className="feature-tag">
                  {feature.tag}
                </span>

                <h3>{feature.title}</h3>

                <p>{feature.text}</p>

                <div className="feature-arrow">
                  <ArrowUpRight size={19} />
                </div>

              </motion.article>

            );

          })}

        </div>

      </section>


      {/* ==================================
          PREDICTION STUDIO
      ================================== */}

      <PredictionStudio />


      {/* ==================================
          WORKFLOW
      ================================== */}

      <section
        className="workflow-section container"
        id="workflow"
      >

        <div className="workflow-panel">

          <div className="workflow-copy">

            <span className="section-kicker">
              THE JOURNEY
            </span>

            <h2>

              From raw data

              <br />

              to <span className="gradient-text">
                intelligent insights.
              </span>

            </h2>

            <p>
              A complete Data Science workflow combining Python,
              statistical analysis and Machine Learning.
            </p>

            <a href="#home" className="workflow-link">

              Back to top

              <ArrowUpRight size={17} />

            </a>

          </div>


          <div className="workflow-steps">

            <div className="workflow-step">

              <span>01</span>

              <div>

                <h4>Discover</h4>

                <p>Understand and prepare the data.</p>

              </div>

              <Users size={21} />

            </div>


            <div className="workflow-step">

              <span>02</span>

              <div>

                <h4>Analyze</h4>

                <p>Find patterns and meaningful relationships.</p>

              </div>

              <Activity size={21} />

            </div>


            <div className="workflow-step">

              <span>03</span>

              <div>

                <h4>Predict</h4>

                <p>Train and evaluate machine learning models.</p>

              </div>

              <BrainCircuit size={21} />

            </div>

          </div>

        </div>

      </section>


      {/* ==================================
          CREATOR & CONTACT SECTION
      ================================== */}

      <ContactSection />


      {/* ==================================
          FOOTER
      ================================== */}

      <footer className="footer container">

        <a href="#home" className="brand footer-brand">

          <span className="brand-icon">
            <Activity size={19} />
          </span>

          <span>
            PeoplePulse<span className="brand-ai"> AI</span>
          </span>

        </a>


        <p>
          Built with passion by Darshana Sonar.
        </p>


        <span className="footer-credit">
          © 2026 PEOPLEPULSE AI · ALL RIGHTS RESERVED
        </span>

      </footer>

    </main>
  );
}
