
import { motion } from "motion/react";
import {
  ArrowUpRight,
  BrainCircuit,
  Code2,
  Globe,
  Mail,
  Sparkles,
  Send,
  UserRound,
  Layers3
} from "lucide-react";

import "./ContactSection.css";

const EMAIL = "darshnasonar7@gmail.com";

const LINKEDIN =
  "https://www.linkedin.com/in/darshna-sonar-20b594340/";

export default function ContactSection() {
  return (
    <section className="creator-section" id="contact">

      <div className="creator-glow creator-glow-one" />
      <div className="creator-glow creator-glow-two" />

      <div className="creator-container">

        {/* SECTION HEADING */}

        <motion.div
          className="creator-heading"
          initial={{ opacity: 0, y: 25 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          transition={{ duration: 0.7 }}
        >
          <span className="creator-kicker">
            <Sparkles size={15} />
            THE PERSON BEHIND THE PROJECT
          </span>

          <h2>
            Meet the mind
            <br />
            <span>behind PeoplePulse AI.</span>
          </h2>

          <p>
            Every meaningful project begins with curiosity,
            creativity and a passion for solving problems.
          </p>
        </motion.div>

        {/* CREATOR PROFILE */}

        <motion.div
          className="creator-profile"
          initial={{ opacity: 0, y: 30 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          transition={{ duration: 0.75 }}
        >

          <div className="creator-profile-left">

            <div className="creator-avatar">
              <UserRound size={43} strokeWidth={1.5} />
              <span className="avatar-sparkle">
                <Sparkles size={15} />
              </span>
            </div>

            <div className="creator-tag">
              <span className="creator-live-dot" />
              PROJECT CREATOR
            </div>

            <h3>Darshana Sonar</h3>

            <p className="creator-role">
              B.Tech in Artificial Intelligence
              & Data Science
            </p>

            <p className="creator-bio">
              Passionate about Data Science, Machine Learning
              and building intelligent applications.
              I enjoy transforming data into meaningful insights
              and creating practical solutions using technology.
            </p>

            <a
              href={LINKEDIN}
              target="_blank"
              rel="noopener noreferrer"
              className="creator-linkedin"
            >
              <Globe size={17} />
              Connect on LinkedIn
              <ArrowUpRight size={16} />
            </a>

          </div>

          <div className="creator-profile-right">

            <span className="creator-side-label">
              AREAS OF INTEREST
            </span>

            <div className="creator-interest">
              <div className="creator-interest-icon purple-interest">
                <BrainCircuit size={21} />
              </div>

              <div>
                <h4>Machine Learning</h4>
                <p>Predictive modelling and intelligent systems</p>
              </div>
            </div>

            <div className="creator-interest">
              <div className="creator-interest-icon cyan-interest">
                <Layers3 size={21} />
              </div>

              <div>
                <h4>Data Science</h4>
                <p>Data exploration and meaningful insights</p>
              </div>
            </div>

            <div className="creator-interest">
              <div className="creator-interest-icon pink-interest">
                <Code2 size={21} />
              </div>

              <div>
                <h4>AI Applications</h4>
                <p>Building practical technology solutions</p>
              </div>
            </div>

          </div>

        </motion.div>

        {/* CONTACT / COLLABORATION CTA */}

        <motion.div
          className="collaboration-card"
          initial={{ opacity: 0, y: 35 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          transition={{ duration: 0.75 }}
        >

          <div className="collaboration-decoration">
            <BrainCircuit size={150} strokeWidth={0.7} />
          </div>

          <div className="collaboration-content">

            <span className="creator-kicker">
              <Sparkles size={15} />
              LET'S CREATE SOMETHING NEW
            </span>

            <h2>
              Have an AI idea?
              <br />
              <span>Let's build it together.</span>
            </h2>

            <p>
              Interested in Machine Learning projects, AI applications,
              technical collaborations or sharing innovative ideas?
              I'd love to connect and explore what's possible.
            </p>

            <div className="collaboration-actions">

              <a
                href={`mailto:${EMAIL}?subject=${encodeURIComponent(
                  "AI / Machine Learning Project Collaboration"
                )}&body=${encodeURIComponent(
                  "Hi Darshana,\n\nI would like to connect with you regarding an AI / Machine Learning project.\n\n"
                )}`}
                className="contact-email-button"
              >
                <Mail size={18} />
                Let's Connect
                <ArrowUpRight size={17} />
              </a>

              <a
                href={LINKEDIN}
                target="_blank"
                rel="noopener noreferrer"
                className="contact-social-button"
              >
                <Globe size={18} />
                LinkedIn
              </a>

            </div>

            <div className="creator-email">
              <Send size={15} />
              <a href={`mailto:${EMAIL}`}>
                {EMAIL}
              </a>
            </div>

          </div>

        </motion.div>

      </div>
    </section>
  );
}
