
import customtkinter as ctk
from Parent_Agent.parent_agent import ParentAgent
from datetime import datetime

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

NAVY = "#142D50"
BLUE = "#2457A6"
LIGHT = "#F3F6FA"
WHITE = "#FFFFFF"
GREEN = "#16845B"
RED = "#C04444"
TEXT = "#263B59"
MUTED = "#718096"


class MultiAgentGUI(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Intelligent Multi-Agent Collaboration and Reasoning System")
        self.geometry("1350x900")
        self.minsize(1050, 750)
        self.configure(fg_color=LIGHT)

        self.parent = ParentAgent()
        self.history = []
        self.animation_token = 0
        self.agent_status_labels = {}
        self.running = False

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.create_sidebar()
        self.create_main_area()

    def create_sidebar(self):

        self.sidebar = ctk.CTkFrame(
            self,
            width=225,
            corner_radius=0,
            fg_color=NAVY
        )

        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_propagate(False)

        ctk.CTkLabel(
            self.sidebar,
            text="MULTI-AGENT\nREASONING SYSTEM",
            font=("Georgia", 19, "bold"),
            text_color=WHITE,
            justify="center"
        ).pack(pady=(35, 10), padx=8)

        ctk.CTkLabel(
            self.sidebar,
            text="KNOWLEDGE REPRESENTATION\nAND REASONING",
            font=("Arial", 10),
            text_color="#B8C9DD",
            justify="center"
        ).pack(pady=10)

        ctk.CTkFrame(
            self.sidebar,
            height=2,
            fg_color="#385474"
        ).pack(fill="x", padx=22, pady=25)

        ctk.CTkLabel(
            self.sidebar,
            text="MAIN MENU",
            font=("Arial", 11, "bold"),
            text_color="#9EB3CC"
        ).pack(anchor="w", padx=22, pady=10)

        self.nav_button("Dashboard", lambda: self.show_page("dashboard"))
        self.nav_button("Agent Information", lambda: self.show_page("agents"))
        self.nav_button("Decision History", lambda: self.show_page("history"))
        self.nav_button("About Project", lambda: self.show_page("about"))

        ctk.CTkFrame(
            self.sidebar,
            fg_color="#385474",
            height=2
        ).pack(fill="x", padx=22, pady=25)

        ctk.CTkLabel(
            self.sidebar,
            text="SYSTEM STATUS",
            font=("Arial", 11, "bold"),
            text_color="#9EB3CC"
        ).pack(pady=(10, 5))

        ctk.CTkLabel(
            self.sidebar,
            text="● SYSTEM READY",
            font=("Arial", 12, "bold"),
            text_color="#63D6A6"
        ).pack(pady=8)

        ctk.CTkLabel(
            self.sidebar,
            text="KR & R PROJECT\nVersion 1.0",
            font=("Georgia", 12),
            text_color="#C3D0E0",
            justify="center"
        ).pack(side="bottom", pady=25)

    def nav_button(self, text, command):

        ctk.CTkButton(
            self.sidebar,
            text=text,
            command=command,
            height=42,
            corner_radius=7,
            anchor="w",
            fg_color="transparent",
            hover_color="#29476D",
            text_color=WHITE,
            font=("Arial", 13)
        ).pack(fill="x", padx=14, pady=5)

    def create_main_area(self):

        self.main = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        self.main.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=25,
            pady=20
        )

        self.main.grid_columnconfigure(0, weight=1)
        self.main.grid_rowconfigure(2, weight=1)

        self.header = ctk.CTkLabel(
            self.main,
            text="Intelligent Multi-Agent System",
            font=("Georgia", 27, "bold"),
            text_color=NAVY
        )

        self.header.grid(row=0, column=0, sticky="w")

        self.subtitle = ctk.CTkLabel(
            self.main,
            text="Collaborative Logic • Reasoning • Intelligent Decisions",
            font=("Georgia", 13, "italic"),
            text_color=MUTED
        )

        self.subtitle.grid(row=1, column=0, sticky="w", pady=(5, 15))

        self.content = ctk.CTkFrame(
            self.main,
            fg_color="transparent"
        )

        self.content.grid(row=2, column=0, sticky="nsew")
        self.content.grid_columnconfigure(0, weight=1)
        self.content.grid_rowconfigure(3, weight=1)

        self.show_page("dashboard")

    def clear_content(self):

        for widget in self.content.winfo_children():
            widget.destroy()

        self.agent_status_labels = {}

    def show_page(self, page):

        self.clear_content()

        if page == "dashboard":
            self.dashboard_page()

        elif page == "agents":
            self.agents_page()

        elif page == "history":
            self.history_page()

        elif page == "about":
            self.about_page()

    def create_agent_cards(self):

        cards = ctk.CTkFrame(
            self.content,
            fg_color="transparent"
        )

        cards.grid(row=0, column=0, sticky="ew", pady=8)
        cards.grid_columnconfigure((0, 1, 2), weight=1)

        agents = [
            ("PARENT AGENT", "User Interaction", "01"),
            ("LOGICAL AGENT", "Facts and Rule Evaluation", "02"),
            ("REASONING AGENT", "Inference and Conclusions", "03")
        ]

        colors = ["#EAF1FC", "#EAF5F1", "#F0ECFA"]
        keys = ["parent", "logical", "reasoning"]

        for i, (name, description, number) in enumerate(agents):

            card = ctk.CTkFrame(
                cards,
                fg_color=WHITE,
                corner_radius=10,
                border_width=1,
                border_color="#DCE4EE"
            )

            card.grid(row=0, column=i, padx=6, sticky="ew")

            ctk.CTkLabel(
                card,
                text=number,
                font=("Georgia", 18, "bold"),
                text_color=BLUE,
                fg_color=colors[i],
                corner_radius=20,
                width=42,
                height=42
            ).pack(pady=(12, 6))

            ctk.CTkLabel(
                card,
                text=name,
                font=("Arial", 13, "bold"),
                text_color=NAVY
            ).pack(pady=3)

            ctk.CTkLabel(
                card,
                text=description,
                font=("Arial", 10),
                text_color=MUTED
            ).pack(pady=(2, 7))

            status = ctk.CTkLabel(
                card,
                text="● Ready",
                font=("Arial", 11, "bold"),
                text_color=GREEN
            )

            status.pack(pady=(0, 12))
            self.agent_status_labels[keys[i]] = status

    def update_agent_status(self, agent, message, color):

        if agent in self.agent_status_labels:
            self.agent_status_labels[agent].configure(
                text="● " + message,
                text_color=color
            )

    def dashboard_page(self):

        self.create_agent_cards()

        flow = ctk.CTkFrame(
            self.content,
            fg_color=WHITE,
            corner_radius=10
        )

        flow.grid(row=1, column=0, sticky="ew", pady=10)

        ctk.CTkLabel(
            flow,
            text="AGENT COLLABORATION WORKFLOW",
            font=("Arial", 13, "bold"),
            text_color=NAVY
        ).pack(pady=(12, 8))

        ctk.CTkLabel(
            flow,
            text="PARENT AGENT  →  LOGICAL AGENT  →  REASONING AGENT  →  PARENT AGENT",
            font=("Arial", 12, "bold"),
            text_color=BLUE
        ).pack(pady=(3, 14))

        input_card = ctk.CTkFrame(
            self.content,
            fg_color=WHITE,
            corner_radius=10
        )

        input_card.grid(row=2, column=0, sticky="ew", pady=10)

        ctk.CTkLabel(
            input_card,
            text="STUDENT INFORMATION",
            font=("Arial", 14, "bold"),
            text_color=NAVY
        ).pack(anchor="w", padx=16, pady=(12, 8))

        fields = ctk.CTkFrame(
            input_card,
            fg_color="transparent"
        )

        fields.pack(fill="x", padx=10, pady=(0, 12))

        self.marks = ctk.CTkEntry(
            fields,
            placeholder_text="Student Marks (0-100)",
            height=40
        )

        self.marks.pack(side="left", fill="x", expand=True, padx=6)

        self.attendance = ctk.CTkEntry(
            fields,
            placeholder_text="Attendance (0-100)",
            height=40
        )

        self.attendance.pack(side="left", fill="x", expand=True, padx=6)

        self.run_button = ctk.CTkButton(
            fields,
            text="Run Analysis",
            height=40,
            width=145,
            fg_color=BLUE,
            hover_color="#173E7A",
            font=("Arial", 12, "bold"),
            command=self.run_agents
        )

        self.run_button.pack(side="left", padx=6)

        ctk.CTkButton(
            fields,
            text="Clear",
            height=40,
            width=80,
            fg_color="#64748B",
            hover_color="#475569",
            command=self.reset_dashboard
        ).pack(side="left", padx=6)

        lower = ctk.CTkFrame(
            self.content,
            fg_color="transparent"
        )

        lower.grid(row=3, column=0, sticky="nsew", pady=8)
        lower.grid_columnconfigure(0, weight=3)
        lower.grid_columnconfigure(1, weight=2)
        lower.grid_rowconfigure(0, weight=1)

        communication = ctk.CTkFrame(
            lower,
            fg_color=WHITE,
            corner_radius=10
        )

        communication.grid(row=0, column=0, sticky="nsew", padx=(0, 7))

        ctk.CTkLabel(
            communication,
            text="AGENT COMMUNICATION LOG",
            font=("Arial", 14, "bold"),
            text_color=NAVY
        ).pack(anchor="w", padx=14, pady=12)

        self.log = ctk.CTkTextbox(
            communication,
            font=("Arial", 12),
            fg_color="#F7F9FC",
            text_color=TEXT,
            wrap="word"
        )

        self.log.pack(fill="both", expand=True, padx=12, pady=(0, 12))

        self.log.insert(
            "end",
            "SYSTEM INITIALIZED\n\n"
            "Parent Agent: Ready to receive user queries.\n\n"
            "Logical Agent: Ready to evaluate facts and rules.\n\n"
            "Reasoning Agent: Ready to perform inference.\n\n"
            "System is waiting for student information."
        )

        self.log.configure(state="disabled")

        decision = ctk.CTkFrame(
            lower,
            fg_color=NAVY,
            corner_radius=10
        )

        decision.grid(row=0, column=1, sticky="nsew", padx=(7, 0))

        ctk.CTkLabel(
            decision,
            text="FINAL DECISION",
            font=("Arial", 15, "bold"),
            text_color=WHITE
        ).pack(pady=(25, 15))

        self.decision_status = ctk.CTkLabel(
            decision,
            text="PENDING",
            font=("Georgia", 23, "bold"),
            text_color="#C3D0E0"
        )

        self.decision_status.pack(pady=10)

        self.decision_text = ctk.CTkLabel(
            decision,
            text="Waiting for system analysis...",
            font=("Arial", 13),
            text_color=WHITE,
            wraplength=230
        )

        self.decision_text.pack(padx=15, pady=10)

        self.decision_details = ctk.CTkLabel(
            decision,
            text="",
            font=("Arial", 11),
            text_color="#C3D0E0",
            wraplength=230
        )

        self.decision_details.pack(pady=10)

    def add_log(self, message):

        self.log.configure(state="normal")
        self.log.insert("end", message + "\n\n")
        self.log.see("end")
        self.log.configure(state="disabled")

    def run_agents(self):

        if self.running:
            return

        try:
            marks = int(self.marks.get())
            attendance = int(self.attendance.get())

            if not 0 <= marks <= 100:
                raise ValueError

            if not 0 <= attendance <= 100:
                raise ValueError

        except ValueError:

            self.decision_status.configure(
                text="INVALID INPUT",
                text_color="#FF8585"
            )

            self.decision_text.configure(
                text="Enter valid numbers between 0 and 100."
            )

            self.decision_details.configure(text="")
            return

        self.running = True
        self.run_button.configure(state="disabled", text="Processing...")

        self.animation_token += 1
        token = self.animation_token

        question = "Is this student eligible for scholarship?"

        try:
            self.parent = ParentAgent()
            self.parent.add_student_data(marks, attendance)

            response = self.parent.process_question(question)

            logical = response["logical_response"]
            reasoning = response["reasoning_response"]
            final_answer = response["final_answer"]

        except Exception as error:

            self.running = False
            self.run_button.configure(state="normal", text="Run Analysis")

            self.add_log("SYSTEM ERROR\n" + str(error))

            self.decision_status.configure(
                text="SYSTEM ERROR",
                text_color="#FF8585"
            )

            self.decision_text.configure(
                text="An error occurred during agent processing."
            )
            return

        eligible = (
            "eligible" in final_answer.lower()
            and "not eligible" not in final_answer.lower()
        )

        timestamp = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

        self.history.append({
            "time": timestamp,
            "marks": marks,
            "attendance": attendance,
            "result": final_answer
        })

        self.log.configure(state="normal")
        self.log.delete("1.0", "end")
        self.log.insert("end", "========== MULTI-AGENT COMMUNICATION ==========\n\n")
        self.log.configure(state="disabled")

        self.decision_status.configure(
            text="PROCESSING...",
            text_color="#F0B84B"
        )

        self.decision_text.configure(
            text="Agents are communicating..."
        )

        self.decision_details.configure(text="")

        self.update_agent_status("parent", "Processing", "#D69E36")
        self.update_agent_status("logical", "Ready", GREEN)
        self.update_agent_status("reasoning", "Ready", GREEN)

        messages = [
            (
                "PARENT AGENT",
                "User query received.\n"
                + question
                + f"\nStudent Marks: {marks}"
                + f"\nAttendance: {attendance}%"
            ),
            (
                "PARENT → LOGICAL AGENT",
                "Sending student information for logical evaluation."
            ),
            (
                "LOGICAL AGENT",
                "Evaluating knowledge base rules.\n"
                + f"Logical Results: {logical['results']}"
            ),
            (
                "LOGICAL → REASONING AGENT",
                "Forwarding logical results for further reasoning."
            ),
            (
                "REASONING AGENT",
                "Performing inference using logical results.\n"
                + f"Inferred Facts: {reasoning['inferred_facts']}"
            ),
            (
                "REASONING → PARENT AGENT",
                "Returning reasoning results to Parent Agent."
            ),
            (
                "PARENT AGENT",
                "Both agent responses received.\n"
                "Final decision generated successfully."
            )
        ]

        def show_next(index):

            if token != self.animation_token:
                return

            if index < len(messages):

                agent, message = messages[index]

                if index == 0:
                    self.update_agent_status("parent", "Receiving Query", "#D69E36")

                elif index == 1:
                    self.update_agent_status("parent", "Sending Request", BLUE)
                    self.update_agent_status("logical", "Receiving", "#D69E36")

                elif index == 2:
                    self.update_agent_status("logical", "Evaluating Rules", "#D69E36")

                elif index == 3:
                    self.update_agent_status("logical", "Completed", GREEN)
                    self.update_agent_status("reasoning", "Receiving", "#D69E36")

                elif index == 4:
                    self.update_agent_status("reasoning", "Performing Inference", "#D69E36")

                elif index == 5:
                    self.update_agent_status("reasoning", "Completed", GREEN)
                    self.update_agent_status("parent", "Receiving Results", "#D69E36")

                elif index == 6:
                    self.update_agent_status("parent", "Generating Decision", "#D69E36")

                self.add_log(
                    f"[STEP {index + 1}] {agent}\n{message}"
                    "\n----------------------------------------"
                )

                self.after(850, lambda: show_next(index + 1))

            else:

                self.add_log(
                    "========== COMMUNICATION COMPLETED =========="
                )

                self.update_agent_status("parent", "Completed", GREEN)
                self.update_agent_status("logical", "Completed", GREEN)
                self.update_agent_status("reasoning", "Completed", GREEN)

                if eligible:
                    self.decision_status.configure(
                        text="ELIGIBLE",
                        text_color="#63D6A6"
                    )
                else:
                    self.decision_status.configure(
                        text="NOT ELIGIBLE",
                        text_color="#FF8585"
                    )

                self.decision_text.configure(
                    text=final_answer,
                    text_color=WHITE
                )

                self.decision_details.configure(
                    text=f"Marks: {marks}/100\nAttendance: {attendance}%"
                )

                self.running = False

                self.run_button.configure(
                    state="normal",
                    text="Run Analysis"
                )

        show_next(0)

    def reset_dashboard(self):

        self.animation_token += 1
        self.running = False

        self.marks.delete(0, "end")
        self.attendance.delete(0, "end")

        self.log.configure(state="normal")
        self.log.delete("1.0", "end")
        self.log.insert(
            "end",
            "SYSTEM READY\n\nWaiting for new student information."
        )
        self.log.configure(state="disabled")

        self.decision_status.configure(
            text="PENDING",
            text_color="#C3D0E0"
        )

        self.decision_text.configure(
            text="Waiting for system analysis..."
        )

        self.decision_details.configure(text="")

        self.run_button.configure(
            state="normal",
            text="Run Analysis"
        )

        for agent in self.agent_status_labels:
            self.update_agent_status(agent, "Ready", GREEN)

    def agents_page(self):

        ctk.CTkLabel(
            self.content,
            text="AGENT INFORMATION",
            font=("Georgia", 23, "bold"),
            text_color=NAVY
        ).pack(anchor="w", pady=15)

        descriptions = [
            (
                "PARENT AGENT",
                "Acts as the main controller. Receives user queries, "
                "manages the Knowledge Base and coordinates both agents."
            ),
            (
                "LOGICAL AGENT",
                "Evaluates facts and logical rules using the information "
                "stored in the Knowledge Base."
            ),
            (
                "REASONING AGENT",
                "Uses forward chaining and backward chaining to derive "
                "new facts and evaluate conclusions."
            )
        ]

        for name, description in descriptions:

            card = ctk.CTkFrame(
                self.content,
                fg_color=WHITE,
                corner_radius=10
            )

            card.pack(fill="x", pady=10)

            ctk.CTkLabel(
                card,
                text=name,
                font=("Arial", 16, "bold"),
                text_color=BLUE
            ).pack(anchor="w", padx=20, pady=(15, 5))

            ctk.CTkLabel(
                card,
                text=description,
                font=("Arial", 13),
                text_color=TEXT,
                wraplength=850,
                justify="left"
            ).pack(anchor="w", padx=20, pady=(5, 18))

    def history_page(self):

        ctk.CTkLabel(
            self.content,
            text="DECISION HISTORY",
            font=("Georgia", 23, "bold"),
            text_color=NAVY
        ).pack(anchor="w", pady=15)

        history_box = ctk.CTkTextbox(
            self.content,
            font=("Arial", 13),
            fg_color=WHITE,
            text_color=TEXT
        )

        history_box.pack(fill="both", expand=True, pady=10)

        if not self.history:

            history_box.insert(
                "end",
                "No previous decisions available."
            )

        else:

            for item in reversed(self.history):

                history_box.insert(
                    "end",
                    f"Date: {item['time']}\n"
                    f"Marks: {item['marks']}\n"
                    f"Attendance: {item['attendance']}%\n"
                    f"Decision: {item['result']}\n"
                    "----------------------------------\n\n"
                )

        history_box.configure(state="disabled")

    def about_page(self):

        ctk.CTkLabel(
            self.content,
            text="ABOUT THE PROJECT",
            font=("Georgia", 23, "bold"),
            text_color=NAVY
        ).pack(anchor="w", pady=15)

        description = (
            "INTELLIGENT MULTI-AGENT COLLABORATION "
            "AND REASONING SYSTEM\n\n"
            "Course: Knowledge Representation and Reasoning (KR & R)\n\n"
            "PROJECT OVERVIEW\n"
            "This project demonstrates a multi-agent architecture "
            "in which a Parent Agent coordinates a Logical Agent "
            "and a Reasoning Agent.\n\n"
            "KNOWLEDGE REPRESENTATION\n"
            "Facts and rules are stored in a Knowledge Base.\n\n"
            "LOGICAL PROCESSING\n"
            "The Logical Agent evaluates facts and conditions.\n\n"
            "REASONING TECHNIQUES\n"
            "The Reasoning Agent uses forward chaining and "
            "backward chaining.\n\n"
            "APPLICATION\n"
            "Student scholarship eligibility evaluation.\n\n"
            "TECHNOLOGY\n"
            "Python and CustomTkinter."
        )

        ctk.CTkLabel(
            self.content,
            text=description,
            font=("Arial", 14),
            text_color=TEXT,
            fg_color=WHITE,
            corner_radius=10,
            justify="left",
            anchor="nw",
            wraplength=850
        ).pack(
            fill="both",
            expand=True,
            pady=10,
            padx=5
        )


if __name__ == "__main__":
    app = MultiAgentGUI()
    app.mainloop()
