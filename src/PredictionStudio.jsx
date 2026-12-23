
import { useEffect, useState } from "react";
import { motion, AnimatePresence } from "motion/react";
import {
  Activity,
  ArrowUpRight,
  BrainCircuit,
  CheckCircle2,
  CircleAlert,
  LoaderCircle,
  RefreshCw,
  ShieldCheck,
  Sparkles,
  Zap
} from "lucide-react";

import "./PredictionStudio.css";

const API_BASE_URL = (
  import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000"
).replace(/\/$/, "");

const initialForm = {
  Age: 35,
  Gender: "Female",
  MaritalStatus: "Married",
  BusinessTravel: "Travel_Rarely",
  DistanceFromHome: 10,
  Education: 3,
  EducationField: "Life Sciences",
  Department: "Research & Development",

  JobRole: "Research Scientist",
  JobLevel: 2,
  DailyRate: 800,
  HourlyRate: 65,
  MonthlyIncome: 5000,
  MonthlyRate: 14000,
  OverTime: "No",
  PercentSalaryHike: 14,
  PerformanceRating: 3,

  EnvironmentSatisfaction: 3,
  JobInvolvement: 3,
  JobSatisfaction: 3,
  RelationshipSatisfaction: 3,
  WorkLifeBalance: 3,
  TrainingTimesLastYear: 3,

  NumCompaniesWorked: 2,
  TotalWorkingYears: 10,
  YearsAtCompany: 5,
  YearsInCurrentRole: 3,
  YearsSinceLastPromotion: 1,
  YearsWithCurrManager: 3,
  StockOptionLevel: 1
};

const sections = [
  {
    title: "Personal & Demographics",
    subtitle: "Employee background and personal profile",
    number: "01",
    fields: [
      { name: "Age", label: "Age", min: 18, max: 60 },
      {
        name: "Gender",
        label: "Gender",
        options: ["Female", "Male"]
      },
      {
        name: "MaritalStatus",
        label: "Marital Status",
        options: ["Divorced", "Married", "Single"]
      },
      {
        name: "BusinessTravel",
        label: "Business Travel",
        options: [
          "Non-Travel",
          "Travel_Frequently",
          "Travel_Rarely"
        ]
      },
      {
        name: "DistanceFromHome",
        label: "Distance From Home",
        min: 1,
        max: 29
      },
      {
        name: "Education",
        label: "Education Level",
        min: 1,
        max: 5
      },
      {
        name: "EducationField",
        label: "Education Field",
        options: [
          "Human Resources",
          "Life Sciences",
          "Marketing",
          "Medical",
          "Other",
          "Technical Degree"
        ]
      },
      {
        name: "Department",
        label: "Department",
        options: [
          "Human Resources",
          "Research & Development",
          "Sales"
        ]
      }
    ]
  },
  {
    title: "Job & Compensation",
    subtitle: "Role, salary and work-related information",
    number: "02",
    fields: [
      {
        name: "JobRole",
        label: "Job Role",
        options: [
          "Healthcare Representative",
          "Human Resources",
          "Laboratory Technician",
          "Manager",
          "Manufacturing Director",
          "Research Director",
          "Research Scientist",
          "Sales Executive",
          "Sales Representative"
        ]
      },
      { name: "JobLevel", label: "Job Level", min: 1, max: 5 },
      { name: "DailyRate", label: "Daily Rate", min: 102, max: 1499 },
      { name: "HourlyRate", label: "Hourly Rate", min: 30, max: 100 },
      {
        name: "MonthlyIncome",
        label: "Monthly Income",
        min: 1009,
        max: 19999
      },
      {
        name: "MonthlyRate",
        label: "Monthly Rate",
        min: 2094,
        max: 26999
      },
      {
        name: "OverTime",
        label: "Overtime",
        options: ["No", "Yes"]
      },
      {
        name: "PercentSalaryHike",
        label: "Salary Hike (%)",
        min: 11,
        max: 25
      },
      {
        name: "PerformanceRating",
        label: "Performance Rating",
        min: 3,
        max: 4
      }
    ]
  },
  {
    title: "Satisfaction & Engagement",
    subtitle: "Workplace satisfaction and engagement indicators",
    number: "03",
    fields: [
      {
        name: "EnvironmentSatisfaction",
        label: "Environment Satisfaction",
        min: 1,
        max: 4
      },
      {
        name: "JobInvolvement",
        label: "Job Involvement",
        min: 1,
        max: 4
      },
      {
        name: "JobSatisfaction",
        label: "Job Satisfaction",
        min: 1,
        max: 4
      },
      {
        name: "RelationshipSatisfaction",
        label: "Relationship Satisfaction",
        min: 1,
        max: 4
      },
      {
        name: "WorkLifeBalance",
        label: "Work-Life Balance",
        min: 1,
        max: 4
      },
      {
        name: "TrainingTimesLastYear",
        label: "Training Times Last Year",
        min: 0,
        max: 6
      }
    ]
  },
  {
    title: "Career History",
    subtitle: "Professional experience and career progression",
    number: "04",
    fields: [
      {
        name: "NumCompaniesWorked",
        label: "Previous Companies Worked",
        min: 0,
        max: 9
      },
      {
        name: "TotalWorkingYears",
        label: "Total Working Years",
        min: 0,
        max: 40
      },
      {
        name: "YearsAtCompany",
        label: "Years At Company",
        min: 0,
        max: 40
      },
      {
        name: "YearsInCurrentRole",
        label: "Years In Current Role",
        min: 0,
        max: 18
      },
      {
        name: "YearsSinceLastPromotion",
        label: "Years Since Last Promotion",
        min: 0,
        max: 15
      },
      {
        name: "YearsWithCurrManager",
        label: "Years With Current Manager",
        min: 0,
        max: 17
      },
      {
        name: "StockOptionLevel",
        label: "Stock Option Level",
        min: 0,
        max: 3
      }
    ]
  }
];

const numericalFields = sections.flatMap(section =>
  section.fields.filter(field => !field.options)
);

export default function PredictionStudio() {
  const [formData, setFormData] = useState(initialForm);
  const [apiStatus, setApiStatus] = useState("checking");
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState("");

  useEffect(() => {
    let active = true;

    fetch(`${API_BASE_URL}/health`)
      .then(response => {
        if (!response.ok) throw new Error("API unavailable");
        return response.json();
      })
      .then(data => {
        if (active) {
          setApiStatus(
            data.model_loaded ? "online" : "offline"
          );
        }
      })
      .catch(() => {
        if (active) setApiStatus("offline");
      });

    return () => {
      active = false;
    };
  }, []);

  const updateField = (name, value) => {
    setFormData(current => ({
      ...current,
      [name]: value
    }));

    setResult(null);
    setError("");
  };

  const resetForm = () => {
    setFormData(initialForm);
    setResult(null);
    setError("");
  };

  const handleSubmit = async event => {
    event.preventDefault();

    setLoading(true);
    setResult(null);
    setError("");

    try {
      const invalidField = numericalFields.find(field => {
        const value = Number(formData[field.name]);

        return (
          formData[field.name] === "" ||
          !Number.isInteger(value) ||
          value < field.min ||
          value > field.max
        );
      });

      if (invalidField) {
        throw new Error(
          `Please enter a valid ${invalidField.label} (${invalidField.min}-${invalidField.max}).`
        );
      }

      const payload = { ...formData };

      numericalFields.forEach(field => {
        payload[field.name] = Number(payload[field.name]);
      });

      const response = await fetch(`${API_BASE_URL}/predict`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "Accept": "application/json"
        },
        body: JSON.stringify(payload)
      });

      const data = await response.json();

      if (!response.ok) {
        const message = Array.isArray(data.detail)
          ? data.detail.map(item => item.msg).join(", ")
          : data.detail;

        throw new Error(message || `Request failed: ${response.status}`);
      }

      setResult(data);
      setApiStatus("online");

    } catch (err) {
      setError(
        err.message ||
        "Unable to connect to the prediction service."
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <section className="prediction-section" id="prediction">
      <div className="prediction-container">

        <motion.div
          className="prediction-heading"
          initial={{ opacity: 0, y: 25 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          transition={{ duration: 0.7 }}
        >
          <span className="prediction-kicker">
            <Sparkles size={14} />
            INTERACTIVE MACHINE LEARNING
          </span>

          <h2>
            Explore the power of
            <br />
            <span>predictive intelligence.</span>
          </h2>

          <p>
            Enter a fictional employee profile and explore
            how the trained Machine Learning model responds.
          </p>
        </motion.div>

        <div className="prediction-status">
          <div className="status-left">
            <span
              className={`api-indicator ${
                apiStatus === "online"
                  ? "is-online"
                  : apiStatus === "offline"
                    ? "is-offline"
                    : ""
              }`}
            />

            <span>
              {apiStatus === "online"
                ? "Prediction API connected"
                : apiStatus === "offline"
                  ? "Prediction API unavailable"
                  : "Checking API connection..."}
            </span>
          </div>

          <span className="api-model">
            <BrainCircuit size={15} />
            LOGISTIC REGRESSION
          </span>
        </div>

        <form onSubmit={handleSubmit}>
          <div className="prediction-groups">

            {sections.map((section, index) => (
              <motion.div
                className="prediction-card"
                key={section.number}
                initial={{ opacity: 0, y: 25 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true }}
                transition={{
                  duration: 0.55,
                  delay: index * 0.08
                }}
              >
                <div className="prediction-card-heading">
                  <div className="prediction-number">
                    {section.number}
                  </div>

                  <div>
                    <h3>{section.title}</h3>
                    <p>{section.subtitle}</p>
                  </div>
                </div>

                <div className="prediction-fields">
                  {section.fields.map(field => (
                    <label
                      className="prediction-field"
                      key={field.name}
                    >
                      <span>{field.label}</span>

                      {field.options ? (
                        <select
                          value={formData[field.name]}
                          onChange={event =>
                            updateField(field.name, event.target.value)
                          }
                          required
                        >
                          {field.options.map(option => (
                            <option key={option} value={option}>
                              {option.replaceAll("_", " ")}
                            </option>
                          ))}
                        </select>
                      ) : (
                        <input
                          type="number"
                          value={formData[field.name]}
                          min={field.min}
                          max={field.max}
                          step="1"
                          required
                          onChange={event =>
                            updateField(field.name, event.target.value)
                          }
                        />
                      )}
                    </label>
                  ))}
                </div>
              </motion.div>
            ))}

          </div>

          <div className="prediction-actions">
            <button
              type="button"
              className="reset-button"
              onClick={resetForm}
              disabled={loading}
            >
              <RefreshCw size={16} />
              Reset demo values
            </button>

            <button
              type="submit"
              className="predict-button"
              disabled={loading || apiStatus !== "online"}
            >
              {loading ? (
                <>
                  <LoaderCircle className="spin-icon" size={18} />
                  Analyzing profile...
                </>
              ) : (
                <>
                  <Zap size={18} />
                  Predict Attrition
                  <ArrowUpRight size={18} />
                </>
              )}
            </button>
          </div>
        </form>

        {error && (
          <motion.div
            className="prediction-error"
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
          >
            <CircleAlert size={20} />
            <span>{error}</span>
          </motion.div>
        )}

        <AnimatePresence>
          {result && (
            <motion.div
              className="prediction-result"
              initial={{ opacity: 0, y: 28, scale: 0.97 }}
              animate={{ opacity: 1, y: 0, scale: 1 }}
              exit={{ opacity: 0, y: 15 }}
              transition={{ duration: 0.45 }}
            >
              <div className="result-topline">
                <span>
                  <Activity size={16} />
                  MODEL PREDICTION RESULT
                </span>
                <span className="result-success">
                  <CheckCircle2 size={15} />
                  Analysis complete
                </span>
              </div>

              <div className="result-content">
                <div className="result-copy">
                  <span className="result-label">
                    PREDICTED CLASS
                  </span>

                  <h3 className={
                    result.prediction_code === 0
                      ? "stay-result"
                      : "leave-result"
                  }>
                    {result.prediction}
                  </h3>

                  <p>
                    The model classified this fictional profile
                    using its current 0.50 probability threshold.
                  </p>

                  <div className="result-model">
                    <BrainCircuit size={17} />
                    {result.model}
                  </div>
                </div>

                <div
                  className="probability-gauge"
                  style={{
                    "--probability": `${result.attrition_probability}%`
                  }}
                >
                  <div className="gauge-inner">
                    <strong>
                      {result.attrition_probability.toFixed(2)}%
                    </strong>
                    <span>ATTRITION PROBABILITY</span>
                  </div>
                </div>
              </div>

              <div className="result-disclaimer">
                <ShieldCheck size={17} />
                <span>{result.disclaimer}</span>
              </div>
            </motion.div>
          )}
        </AnimatePresence>

        <div className="prediction-notice">
          <ShieldCheck size={18} />
          <p>
            Use fictional demonstration data only. This model is
            not a validated employee-risk assessment tool and must
            not be used for hiring, firing or employment decisions.
          </p>
        </div>

      </div>
    </section>
  );
}
