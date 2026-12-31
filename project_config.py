"""Workspace fields and calculation selection."""
def field(key, label, kind="text", choices=(), default=""):
    return dict(key=key, label=label, kind=kind, choices=choices, default=default)


OWNER = field("owner", "Responsible owner")
NAME = field("name", "Record name")
DATE = field("due", "Next review / due date", "date")
STATUS = field("status", "Status", "select", ("Planned", "In progress", "Complete"))
NOTES = field("notes", "Notes", "long")
LIKELIHOOD = field("likelihood", "Likelihood (1–5)", "scale", default=3)
IMPACT = field("impact", "Impact (1–5)", "scale", default=3)


def project(title, description, fields, metric):
    return dict(title=title, description=description, fields=[NAME, OWNER, *fields, NOTES], metric=metric)


PROJECTS = {
    59: project("Data Protection Governance Framework", "Maintain a privacy governance inventory of processing activities.",
                [field("purpose", "Processing purpose"), field("subjects", "Data subject groups"),
                 field("retention", "Retention period (months)", "integer", default=12), DATE, STATUS], "completion"),
}

# Additional workflow fields
PROJECTS[59]["fields"].extend([
    field('categories', 'Data categories', 'long', (), ''),
    field('basis', 'Retention rationale', 'text', (), ''),
])
