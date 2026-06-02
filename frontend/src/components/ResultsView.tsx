import type { CVStructure } from "@/types";
import {
  Card,
  CardContent,
  CardHeader,
  CardTitle,
} from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Separator } from "@/components/ui/separator";
import {
  User,
  Mail,
  Phone,
  MapPin,
  ExternalLink,
  Briefcase,
  GraduationCap,
  FolderOpen,
  Code,
  Globe,
  AlertTriangle,
  FileText,
  Copy,
  Check,
  Award,
  Newspaper,
  Heart,
  Info,
} from "lucide-react";
import { useState } from "react";

interface ResultsViewProps {
  data: CVStructure;
}

export function ResultsView({ data }: ResultsViewProps) {
  const [activeTab, setActiveTab] = useState<"visual" | "json">("visual");
  const [copied, setCopied] = useState(false);

  const copyJson = () => {
    navigator.clipboard.writeText(JSON.stringify(data, null, 2));
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  return (
    <div className="space-y-4">
      {/* Tab switcher */}
      <div className="flex gap-1 rounded-lg bg-muted/50 p-1">
        <button
          onClick={() => setActiveTab("visual")}
          className={`flex-1 rounded-md px-4 py-2 text-sm font-medium transition-all ${activeTab === "visual"
              ? "bg-background text-foreground shadow-sm"
              : "text-muted-foreground hover:text-foreground"
            }`}
        >
          <span className="flex items-center justify-center gap-2">
            <User className="h-4 w-4" />
            Visual
          </span>
        </button>
        <button
          onClick={() => setActiveTab("json")}
          className={`flex-1 rounded-md px-4 py-2 text-sm font-medium transition-all ${activeTab === "json"
              ? "bg-background text-foreground shadow-sm"
              : "text-muted-foreground hover:text-foreground"
            }`}
        >
          <span className="flex items-center justify-center gap-2">
            <FileText className="h-4 w-4" />
            JSON
          </span>
        </button>
      </div>

      {activeTab === "visual" ? (
        <div className="space-y-4 animate-in fade-in-0 slide-in-from-bottom-2 duration-300">
          {/* Identity */}
          {(data.name || data.title) && (
            <Card className="glass border-0">
              <CardContent className="flex items-center gap-4">
                <div className="flex h-14 w-14 shrink-0 items-center justify-center rounded-2xl bg-gradient-to-br from-accent-blue/20 to-accent-purple/20">
                  <User className="h-7 w-7 text-accent-blue" />
                </div>
                <div>
                  {data.name && (
                    <h2 className="text-xl font-bold gradient-text">
                      {data.name}
                    </h2>
                  )}
                  {data.title && (
                    <p className="text-sm text-muted-foreground">
                      {data.title}
                    </p>
                  )}
                </div>
              </CardContent>
            </Card>
          )}

          {/* Contact */}
          {(data.contact.email ||
            data.contact.phone ||
            data.contact.location ||
            data.contact.github ||
            data.contact.linkedin ||
            data.contact.portfolio ||
            data.contact.other_contacts.length > 0) && (
              <Card className="glass border-0">
                <CardHeader>
                  <CardTitle className="text-sm font-semibold uppercase tracking-wider text-muted-foreground">
                    Contact
                  </CardTitle>
                </CardHeader>
                <CardContent>
                  <div className="grid grid-cols-1 gap-3 sm:grid-cols-2">
                    {data.contact.email && (
                      <ContactItem
                        icon={<Mail className="h-4 w-4" />}
                        value={data.contact.email}
                      />
                    )}
                    {data.contact.phone && (
                      <ContactItem
                        icon={<Phone className="h-4 w-4" />}
                        value={data.contact.phone}
                      />
                    )}
                    {data.contact.location && (
                      <ContactItem
                        icon={<MapPin className="h-4 w-4" />}
                        value={data.contact.location}
                      />
                    )}
                    {data.contact.github && (
                      <ContactItem
                        icon={<ExternalLink className="h-4 w-4" />}
                        label="GitHub"
                        value={data.contact.github}
                      />
                    )}
                    {data.contact.linkedin && (
                      <ContactItem
                        icon={<ExternalLink className="h-4 w-4" />}
                        label="LinkedIn"
                        value={data.contact.linkedin}
                      />
                    )}
                    {data.contact.portfolio && (
                      <ContactItem
                        icon={<ExternalLink className="h-4 w-4" />}
                        label="Portfolio"
                        value={data.contact.portfolio}
                      />
                    )}
                    {data.contact.other_contacts.map((contact, i) => (
                      <ContactItem
                        key={i}
                        icon={<ExternalLink className="h-4 w-4" />}
                        label={contact.type}
                        value={contact.value}
                      />
                    ))}
                  </div>
                </CardContent>
              </Card>
            )}

          {/* Professional Summary */}
          {data.professional_summary && (
            <Card className="glass border-0">
              <CardHeader>
                <CardTitle className="text-sm font-semibold uppercase tracking-wider text-muted-foreground">
                  Professional Summary
                </CardTitle>
              </CardHeader>
              <CardContent>
                <p className="text-sm leading-relaxed text-foreground/90">
                  {data.professional_summary}
                </p>
              </CardContent>
            </Card>
          )}

          {/* Work Experience */}
          {data.work_experience.length > 0 && (
            <Card className="glass border-0">
              <CardHeader>
                <CardTitle className="flex items-center gap-2 text-sm font-semibold uppercase tracking-wider text-muted-foreground">
                  <Briefcase className="h-4 w-4" />
                  Work Experience
                </CardTitle>
              </CardHeader>
              <CardContent className="space-y-4">
                {data.work_experience.map((exp, i) => (
                  <div key={i}>
                    {i > 0 && <Separator className="mb-4 opacity-30" />}
                    <div className="space-y-2">
                      <div className="flex flex-wrap items-center gap-2">
                        <h3 className="font-semibold text-foreground">
                          {exp.job_title || "Untitled Role"}
                        </h3>
                        {exp.work_type && (
                          <Badge variant="secondary" className="text-xs">
                            {exp.work_type}
                          </Badge>
                        )}
                        {exp.is_current && (
                          <Badge className="bg-accent-teal/20 text-accent-teal text-xs border-0">
                            Current
                          </Badge>
                        )}
                      </div>
                      {exp.company && (
                        <p className="text-sm text-accent-blue">
                          {exp.company}
                          {exp.location && (
                            <span className="text-muted-foreground">
                              {" "}
                              · {exp.location}
                            </span>
                          )}
                        </p>
                      )}
                      {(exp.start_date || exp.end_date) && (
                        <p className="text-xs text-muted-foreground">
                          {exp.start_date || "?"} →{" "}
                          {exp.is_current
                            ? "Present"
                            : exp.end_date || "?"}
                        </p>
                      )}
                      {exp.duration && (
                        <p className="text-xs text-muted-foreground">
                          Duration: {exp.duration}
                        </p>
                      )}
                      {exp.technologies_used.length > 0 && (
                        <div className="flex flex-wrap gap-1.5">
                          {exp.technologies_used.map((tech, j) => (
                            <Badge
                              key={j}
                              variant="outline"
                              className="text-xs border-accent-blue/30 text-accent-blue"
                            >
                              {tech}
                            </Badge>
                          ))}
                        </div>
                      )}
                      {exp.responsibilities.length > 0 && (
                        <div>
                          <p className="text-xs font-medium text-muted-foreground mt-2">Responsibilities</p>
                          <ul className="mt-1 space-y-1 text-sm text-foreground/80">
                            {exp.responsibilities.map((r, j) => (
                              <li key={j} className="flex gap-2">
                                <span className="mt-1.5 h-1.5 w-1.5 shrink-0 rounded-full bg-accent-purple/60" />
                                {r}
                              </li>
                            ))}
                          </ul>
                        </div>
                      )}
                      {exp.achievements.length > 0 && (
                        <div>
                          <p className="text-xs font-medium text-muted-foreground mt-2">Achievements</p>
                          <ul className="mt-1 space-y-1 text-sm text-foreground/80">
                            {exp.achievements.map((a, j) => (
                              <li key={j} className="flex gap-2">
                                <span className="mt-1.5 h-1.5 w-1.5 shrink-0 rounded-full bg-accent-teal/60" />
                                {a}
                              </li>
                            ))}
                          </ul>
                        </div>
                      )}
                    </div>
                  </div>
                ))}
              </CardContent>
            </Card>
          )}

          {/* Education */}
          {data.education.length > 0 && (
            <Card className="glass border-0">
              <CardHeader>
                <CardTitle className="flex items-center gap-2 text-sm font-semibold uppercase tracking-wider text-muted-foreground">
                  <GraduationCap className="h-4 w-4" />
                  Education
                </CardTitle>
              </CardHeader>
              <CardContent className="space-y-4">
                {data.education.map((edu, i) => (
                  <div key={i}>
                    {i > 0 && <Separator className="mb-4 opacity-30" />}
                    <div className="space-y-1">
                      <h3 className="font-semibold text-foreground">
                        {edu.program_or_degree || "Degree"}
                      </h3>
                      {edu.institution && (
                        <p className="text-sm text-accent-blue">
                          {edu.institution}
                          {edu.location && (
                            <span className="text-muted-foreground">
                              {" "}
                              · {edu.location}
                            </span>
                          )}
                        </p>
                      )}
                      {(edu.start_date || edu.end_date) && (
                        <p className="text-xs text-muted-foreground">
                          {edu.start_date || "?"} →{" "}
                          {edu.is_current
                            ? "Present"
                            : edu.end_date || "?"}
                        </p>
                      )}
                      {edu.gpa && (
                        <p className="text-xs text-muted-foreground">
                          GPA: {edu.gpa}
                        </p>
                      )}
                      {edu.honors.length > 0 && (
                        <div>
                          <p className="text-xs font-medium text-muted-foreground">Honors & Awards</p>
                          <ul className="mt-1 space-y-1 text-sm text-foreground/80">
                            {edu.honors.map((h, j) => (
                              <li key={j} className="flex gap-2">
                                <span className="text-accent-purple">★</span>
                                {h}
                              </li>
                            ))}
                          </ul>
                        </div>
                      )}
                      {edu.relevant_coursework.length > 0 && (
                        <div>
                          <p className="text-xs font-medium text-muted-foreground">Relevant Coursework</p>
                          <div className="mt-1 flex flex-wrap gap-1">
                            {edu.relevant_coursework.map((course, j) => (
                              <Badge
                                key={j}
                                variant="outline"
                                className="text-xs border-accent-purple/30 text-accent-purple"
                              >
                                {course}
                              </Badge>
                            ))}
                          </div>
                        </div>
                      )}
                    </div>
                  </div>
                ))}
              </CardContent>
            </Card>
          )}

          {/* Projects */}
          {data.projects.length > 0 && (
            <Card className="glass border-0">
              <CardHeader>
                <CardTitle className="flex items-center gap-2 text-sm font-semibold uppercase tracking-wider text-muted-foreground">
                  <FolderOpen className="h-4 w-4" />
                  Projects
                </CardTitle>
              </CardHeader>
              <CardContent className="space-y-4">
                {data.projects.map((proj, i) => (
                  <div key={i}>
                    {i > 0 && <Separator className="mb-4 opacity-30" />}
                    <div className="space-y-2">
                      <div className="flex flex-wrap items-center gap-2">
                        <h3 className="font-semibold text-foreground">
                          {proj.name || "Untitled Project"}
                        </h3>
                        {proj.context && (
                          <Badge variant="secondary" className="text-xs">
                            {proj.context}
                          </Badge>
                        )}
                      </div>
                      {proj.date && (
                        <p className="text-xs text-muted-foreground">
                          {proj.date}
                        </p>
                      )}
                      {proj.role && (
                        <p className="text-xs text-accent-blue">
                          Role: {proj.role}
                        </p>
                      )}
                      {proj.url && (
                        <a
                          href={proj.url}
                          target="_blank"
                          rel="noopener noreferrer"
                          className="inline-flex items-center gap-1 text-xs text-accent-blue hover:underline"
                        >
                          <ExternalLink className="h-3 w-3" />
                          View Project
                        </a>
                      )}
                      {proj.technologies.length > 0 && (
                        <div className="flex flex-wrap gap-1.5">
                          {proj.technologies.map((tech, j) => (
                            <Badge
                              key={j}
                              variant="outline"
                              className="text-xs border-accent-blue/30 text-accent-blue"
                            >
                              {tech}
                            </Badge>
                          ))}
                        </div>
                      )}
                      {proj.description.length > 0 && (
                        <ul className="space-y-1 text-sm text-foreground/80">
                          {proj.description.map((d, j) => (
                            <li key={j} className="flex gap-2">
                              <span className="mt-1.5 h-1.5 w-1.5 shrink-0 rounded-full bg-accent-teal/60" />
                              {d}
                            </li>
                          ))}
                        </ul>
                      )}
                    </div>
                  </div>
                ))}
              </CardContent>
            </Card>
          )}

          {/* Skills */}
          {(data.skills.programming_languages.length > 0 ||
            data.skills.web_development.length > 0 ||
            data.skills.databases_and_tools.length > 0 ||
            data.skills.ai_ml.length > 0 ||
            data.skills.core_cs.length > 0 ||
            data.skills.soft_skills.length > 0 ||
            data.skills.certifications.length > 0) && (
              <Card className="glass border-0">
                <CardHeader>
                  <CardTitle className="flex items-center gap-2 text-sm font-semibold uppercase tracking-wider text-muted-foreground">
                    <Code className="h-4 w-4" />
                    Skills
                  </CardTitle>
                </CardHeader>
                <CardContent className="space-y-4">
                  {data.skills.programming_languages.length > 0 && (
                    <SkillGroup
                      label="Programming Languages"
                      items={data.skills.programming_languages}
                      color="accent-purple"
                    />
                  )}
                  {data.skills.web_development.length > 0 && (
                    <SkillGroup
                      label="Web Development"
                      items={data.skills.web_development}
                      color="accent-blue"
                    />
                  )}
                  {data.skills.databases_and_tools.length > 0 && (
                    <SkillGroup
                      label="Databases & Tools"
                      items={data.skills.databases_and_tools}
                      color="accent-teal"
                    />
                  )}
                  {data.skills.ai_ml.length > 0 && (
                    <SkillGroup
                      label="AI / ML"
                      items={data.skills.ai_ml}
                      color="accent-purple"
                    />
                  )}
                  {data.skills.core_cs.length > 0 && (
                    <SkillGroup
                      label="Core CS"
                      items={data.skills.core_cs}
                      color="accent-blue"
                    />
                  )}
                  {data.skills.soft_skills.length > 0 && (
                    <SkillGroup
                      label="Soft Skills"
                      items={data.skills.soft_skills}
                      color="accent-teal"
                    />
                  )}
                  {data.skills.certifications.length > 0 && (
                    <SkillGroup
                      label="Certifications"
                      items={data.skills.certifications}
                      color="accent-purple"
                    />
                  )}
                </CardContent>
              </Card>
            )}

          {/* Languages */}
          {data.languages.length > 0 && (
            <Card className="glass border-0">
              <CardHeader>
                <CardTitle className="flex items-center gap-2 text-sm font-semibold uppercase tracking-wider text-muted-foreground">
                  <Globe className="h-4 w-4" />
                  Languages
                </CardTitle>
              </CardHeader>
              <CardContent>
                <div className="flex flex-wrap gap-3">
                  {data.languages.map((lang, i) => (
                    <div
                      key={i}
                      className="flex items-center gap-2 rounded-lg bg-muted/50 px-3 py-2"
                    >
                      <span className="text-sm font-medium">
                        {lang.language}
                      </span>
                      {lang.level && (
                        <Badge variant="secondary" className="text-xs">
                          {lang.level}
                        </Badge>
                      )}
                    </div>
                  ))}
                </div>
              </CardContent>
            </Card>
          )}

          {/* Certifications */}
          {data.certifications.length > 0 && (
            <Card className="glass border-0">
              <CardHeader>
                <CardTitle className="flex items-center gap-2 text-sm font-semibold uppercase tracking-wider text-muted-foreground">
                  <Award className="h-4 w-4" />
                  Certifications
                </CardTitle>
              </CardHeader>
              <CardContent>
                <ul className="space-y-2 text-sm">
                  {data.certifications.map((cert, i) => (
                    <li key={i} className="flex gap-2 text-foreground/80">
                      <span className="text-accent-teal">✓</span>
                      {cert}
                    </li>
                  ))}
                </ul>
              </CardContent>
            </Card>
          )}

          {/* Publications */}
          {data.publications.length > 0 && (
            <Card className="glass border-0">
              <CardHeader>
                <CardTitle className="flex items-center gap-2 text-sm font-semibold uppercase tracking-wider text-muted-foreground">
                  <Newspaper className="h-4 w-4" />
                  Publications
                </CardTitle>
              </CardHeader>
              <CardContent>
                <ul className="space-y-2 text-sm">
                  {data.publications.map((pub, i) => (
                    <li key={i} className="text-foreground/80">• {pub}</li>
                  ))}
                </ul>
              </CardContent>
            </Card>
          )}

          {/* Volunteer Work */}
          {data.volunteer_work.length > 0 && (
            <Card className="glass border-0">
              <CardHeader>
                <CardTitle className="flex items-center gap-2 text-sm font-semibold uppercase tracking-wider text-muted-foreground">
                  <Heart className="h-4 w-4" />
                  Volunteer Work
                </CardTitle>
              </CardHeader>
              <CardContent>
                <ul className="space-y-2 text-sm">
                  {data.volunteer_work.map((vol, i) => (
                    <li key={i} className="text-foreground/80">• {vol}</li>
                  ))}
                </ul>
              </CardContent>
            </Card>
          )}

          {/* Additional Info */}
          {data.additional_info && (
            <Card className="glass border-0">
              <CardHeader>
                <CardTitle className="flex items-center gap-2 text-sm font-semibold uppercase tracking-wider text-muted-foreground">
                  <Info className="h-4 w-4" />
                  Additional Information
                </CardTitle>
              </CardHeader>
              <CardContent>
                <p className="text-sm leading-relaxed text-foreground/90">
                  {data.additional_info}
                </p>
              </CardContent>
            </Card>
          )}

          {/* Warnings */}
          {data.warnings.length > 0 && (
            <Card className="glass border-0 border-l-2 border-l-yellow-500/50">
              <CardHeader>
                <CardTitle className="flex items-center gap-2 text-sm font-semibold uppercase tracking-wider text-yellow-500">
                  <AlertTriangle className="h-4 w-4" />
                  Warnings
                </CardTitle>
              </CardHeader>
              <CardContent>
                <ul className="space-y-1 text-sm text-yellow-400/80">
                  {data.warnings.map((w, i) => (
                    <li key={i}>• {w}</li>
                  ))}
                </ul>
              </CardContent>
            </Card>
          )}
        </div>
      ) : (
        /* JSON Tab */
        <div className="animate-in fade-in-0 slide-in-from-bottom-2 duration-300">
          <div className="relative">
            <button
              onClick={copyJson}
              className="absolute right-3 top-3 flex items-center gap-1.5 rounded-md bg-muted px-2.5 py-1.5 text-xs text-muted-foreground transition-colors hover:bg-muted/80 hover:text-foreground"
            >
              {copied ? (
                <>
                  <Check className="h-3 w-3" />
                  Copied!
                </>
              ) : (
                <>
                  <Copy className="h-3 w-3" />
                  Copy
                </>
              )}
            </button>
            <pre className="glass overflow-x-auto rounded-xl p-5 text-xs leading-relaxed text-foreground/85">
              <code>{JSON.stringify(data, null, 2)}</code>
            </pre>
          </div>
        </div>
      )}
    </div>
  );
}

function ContactItem({
  icon,
  value,
  label,
}: {
  icon: React.ReactNode;
  value: string;
  label?: string;
}) {
  return (
    <div className="flex items-center gap-2.5 text-sm text-foreground/80">
      <span className="text-muted-foreground">{icon}</span>
      <div className="flex flex-col min-w-0">
        {label && <span className="text-xs text-muted-foreground">{label}</span>}
        <span className="truncate">{value}</span>
      </div>
    </div>
  );
}

function SkillGroup({
  label,
  items,
  color,
}: {
  label: string;
  items: string[];
  color: string;
}) {
  return (
    <div className="space-y-2">
      <p className="text-xs font-medium text-muted-foreground">{label}</p>
      <div className="flex flex-wrap gap-1.5">
        {items.map((item, i) => (
          <Badge
            key={i}
            variant="outline"
            className={`text-xs border-${color}/30 text-${color}`}
          >
            {item}
          </Badge>
        ))}
      </div>
    </div>
  );
}
