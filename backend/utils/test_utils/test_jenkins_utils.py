from backend.utils.jenkins_utils import JenkinsUtils


class TestJenkinsUtils:

    def test_jenkins_version(self):
        print(JenkinsUtils.get_version())

    def test_invoke(self):
        print(JenkinsUtils.invoke("test_tag.py"))
