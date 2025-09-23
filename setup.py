from setuptools import setup, find_packages

setup(
    name="ai_blog_agent_sdk",
    version="0.1.0",
    packages=find_packages(include=['app', 'app.*']),
    install_requires=[
        "pydantic",
        "python-dotenv",
        "posthog"
    ],
    author="Your Name",
    author_email="your.email@example.com",
    description="A simple SDK for the AI Blog Agent.",
    long_description=open('README.md').read(),
    long_description_content_type="text/markdown",
    url="https://github.com/YudingWang/ai-blog-agent-graph",
)
