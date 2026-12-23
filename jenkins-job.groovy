// Creates the Pipeline job. Copy to Jenkins' init.groovy.d folder and restart Jenkins.
import com.cloudbees.jenkins.GitHubPushTrigger
import hudson.plugins.git.BranchSpec
import hudson.plugins.git.GitSCM
import jenkins.model.Jenkins
import org.jenkinsci.plugins.workflow.cps.CpsScmFlowDefinition
import org.jenkinsci.plugins.workflow.job.WorkflowJob

def jenkins = Jenkins.instance
if (jenkins.getItem('cicd-assignment') == null) {
  def job = jenkins.createProject(WorkflowJob, 'cicd-assignment')
  def repo = GitSCM.createRepoList('https://github.com/Umais-02/cicd-assignment-FA23-BSE-080.git', null)
  job.definition = new CpsScmFlowDefinition(new GitSCM(repo, [new BranchSpec('*/main')], null, null, []), 'Jenkinsfile')
  def trigger = new GitHubPushTrigger()
  job.addTrigger(trigger)
  trigger.start(job, true)
  job.save()
}
